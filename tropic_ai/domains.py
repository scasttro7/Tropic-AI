"""Domain packs: the general core plus per-domain traceability chains and mechanical rules.

A pack lives in ``tropic_ai/domain_packs/<name>/`` with a ``profile.json`` and, optionally, a
domain ``SKILL.md`` and ``evals/evals.json`` in the same layout as the guardrail skills.

Maturity labels are part of the profile and are shown in reports:
  evaluated-limited : has an ablation result, with the limits stated in docs/EVALUATION_SUMMARY.md
  experimental      : written by the framework author, NOT reviewed by a domain expert, no results yet

Rules are lexical and conjunctive. They flag candidates for a human or a skill to examine;
they do not decide. An expert in the domain must review each pack before it is trusted.

PASSO A PASSO (PT)
  Etapa 1. list_domains() mostra os pacotes disponíveis; load_profile("legal") carrega um (com extends, se for uma lente).
  Etapa 2. O perfil traz campos da cadeia, relações aceitas, regras e as skills do pacote.
  Etapa 3. apply_rules(claims, perfil) aplica CORE_RULES (todos os domínios) e as regras do pacote; devolve Findings.
  Etapa 4. Para criar um pacote novo: copie uma pasta de domain_packs, edite profile.json, escreva SKILL.md e evals/evals.json (inclua um caso de controle negativo) e rode os testes. Marque maturity como experimental até haver revisão por especialistas.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

from .consistency import Finding
from .ledger import STATUS_RANK, ClaimRecord, EpistemicStatus

PACKS_DIR = Path(__file__).parent / "domain_packs"


@dataclass(frozen=True)
class DomainProfile:
    name: str
    title: str
    maturity: str
    chain_fields: tuple
    required_fields: tuple
    relations: tuple
    skills: tuple
    rules: tuple = field(default_factory=tuple)
    reviewers_needed: str = ""
    pack_dir: Path = PACKS_DIR
    skill_paths: dict = field(default_factory=dict)  # skill name -> directory with SKILL.md (domain skills only)
    extends: str = ""
    last_reviewed: str = ""   # YYYY-MM-DD of the last expert review, empty if never reviewed
    reviewers: tuple = ()     # names or identifiers of reviewers who agreed to be listed

    @property
    def is_unreviewed(self) -> bool:
        return self.maturity == "experimental"

    def review_status(self, today: str | None = None, max_days: int = 365) -> str:
        """unreviewed (no review date), current (reviewed within max_days) or outdated."""
        from datetime import date
        if not self.last_reviewed:
            return "unreviewed"
        t = date.fromisoformat(today) if today else date.today()
        age = (t - date.fromisoformat(self.last_reviewed)).days
        return "current" if age <= max_days else "outdated"


def list_domains(root: Path = PACKS_DIR) -> list[str]:
    return sorted(p.name for p in Path(root).iterdir() if (p / "profile.json").exists())


def _merge(base: tuple, extra: Iterable) -> tuple:
    return base + tuple(x for x in extra if x not in base)


def load_profile(name: str, root: Path = PACKS_DIR) -> DomainProfile:
    """Load a pack. A pack may ``extends`` another (a "lens"): chain fields, required fields,
    relations, skills and rules are merged, with the parent's first."""
    path = Path(root) / name / "profile.json"
    if not path.exists():
        raise ValueError(f"unknown domain {name!r}; available: {list_domains(root)}")
    d = json.loads(path.read_text(encoding="utf-8"))
    pack = Path(root) / name
    chain = tuple(d["chain_fields"])
    required = tuple(d.get("required_fields", chain))
    relations, skills, rules = tuple(d.get("relations", [])), tuple(d.get("skills", [])), tuple(d.get("rules", []))
    paths = {}
    for sk in skills:
        if sk == name and (pack / "SKILL.md").exists():
            paths[sk] = pack
        elif (pack / "skills" / sk / "SKILL.md").exists():
            paths[sk] = pack / "skills" / sk
    parent = d.get("extends", "")
    if parent:
        base = load_profile(parent, root)
        chain, required = _merge(base.chain_fields, chain), _merge(base.required_fields, required)
        relations = _merge(base.relations, relations)
        skills = _merge(tuple(s for s in base.skills if s != "cross-section-consistency"), skills)
        rules = base.rules + rules
        paths = {**base.skill_paths, **paths}
    bad = [f for f in required if f not in chain]
    if bad:
        raise ValueError(f"{name}: required_fields not in chain_fields: {bad}")
    return DomainProfile(name=d["name"], title=d["title"], maturity=d["maturity"], chain_fields=chain,
                         required_fields=required, relations=relations, skills=skills, rules=rules,
                         last_reviewed=d.get("last_reviewed", ""), reviewers=tuple(d.get("reviewers", [])),
                         reviewers_needed=d.get("reviewers_needed", ""), pack_dir=pack,
                         skill_paths=paths, extends=parent)


# Rules applied in every domain. inference_mode follows Peirce's three modes of inference.
CORE_RULES = (
    {"id": "abduction-labeled-as-tested",
     "when": {"field_equals": {"inference_mode": "abduction"}, "min_status": "empirically-supported",
              "field_empty": ["tested_by"]},
     "message": "a claim that came from abduction (a proposed explanation, for example generated by a model) carries an empirical status but no recorded test; abduction proposes, only deduction of consequences and induction by test can raise the status."},
)


def _rule_applies(rule: dict, rec: ClaimRecord) -> bool:
    w = rule.get("when", {})
    if "claim_regex" in w and not re.search(w["claim_regex"], rec.claim, re.IGNORECASE):
        return False
    if "claim_not_regex" in w and re.search(w["claim_not_regex"], rec.claim, re.IGNORECASE):
        return False
    for f, val in w.get("field_equals", {}).items():
        if rec.get_field(f).strip().lower() != str(val).lower():
            return False
    for f, rx in w.get("field_matches", {}).items():
        if not re.search(rx, rec.get_field(f), re.IGNORECASE):
            return False
    if "relation_in" in w and rec.relation not in w["relation_in"]:
        return False
    if "status_in" in w and rec.status.value not in w["status_in"]:
        return False
    if "min_status" in w and STATUS_RANK[rec.status] < STATUS_RANK[EpistemicStatus(w["min_status"])]:
        return False
    if any(rec.get_field(f).strip() for f in w.get("field_empty", [])):
        return False
    if any(not rec.get_field(f).strip() for f in w.get("field_present", [])):
        return False
    return True


def apply_rules(claims: Iterable[ClaimRecord], profile: DomainProfile) -> list[Finding]:
    """Declared-claim checks from the pack's rules (no narrative needed)."""
    out: list[Finding] = []
    for rec in claims:
        for rule in CORE_RULES + tuple(profile.rules):
            if _rule_applies(rule, rec):
                out.append(Finding(rec.claim_id, rule["id"], rec.claim, rule["message"]))
        miss = rec.missing_fields(profile)
        if miss:
            out.append(Finding(rec.claim_id, "incomplete-chain", rec.claim,
                               f"required chain fields empty for domain '{profile.name}': {', '.join(miss)}"))
    return out
