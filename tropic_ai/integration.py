"""Integration of diverse data sources in a socioecological system (tropical pack).

Each claim may declare, in ``extra``: ``source_type`` (see domain_packs/tropical/source_types.json),
``claim_class`` (what kind of statement it makes), ``integration_group`` (claims being combined),
``integration_logic``, ``sampling_frame``, ``participation_record``, ``identification_strategy``
and ``ses_component`` (Ostrom's SES framework vocabulary, used only as a coverage aid).

The checks are about CONSTRUCT VALIDITY, not wording: a source that measures perception cannot,
alone, support a claim about biophysical change; a social-representation study describes a
group's shared meanings, not how many individuals believe something; a causal claim needs a
declared identification strategy. They read declared fields and flag candidates for a person
or for the ses-source-integration skill; they do not judge whether a declaration is true.

PASSO A PASSO (PT)
  Etapa 1. Em cada afirmação, preencha em extra: source_type, claim_class, ses_component e, se houver integração, integration_group e integration_logic.
  Etapa 2. check_source_integration(claims) aponta fonte que não sustenta aquele tipo de afirmação, falta de quadro amostral, falta de registro de participação, lógica de integração ausente e causalidade sem estratégia de identificação.
  Etapa 3. ses_coverage(claims) mostra quais componentes do sistema socioecológico têm evidência e de que tipos de fonte (apoio, não exigência).
  Etapa 4. A lista de tipos de fonte está em domain_packs/tropical/source_types.json e precisa de revisão por especialistas.
"""
from __future__ import annotations

import json
from collections import defaultdict
from functools import lru_cache
from typing import Iterable

from .consistency import Finding
from .domains import PACKS_DIR
from .ledger import ClaimRecord


@lru_cache(maxsize=1)
def source_registry() -> dict:
    return json.loads((PACKS_DIR / "tropical" / "source_types.json").read_text(encoding="utf-8"))


def check_source_integration(claims: Iterable[ClaimRecord], registry: dict | None = None) -> list[Finding]:
    reg = registry or source_registry()
    types, logics, comps = reg["types"], set(reg["integration_logics"]), set(reg["ses_components"])
    out: list[Finding] = []
    claims = list(claims)
    for r in claims:
        st, cc = r.get_field("source_type").strip(), r.get_field("claim_class").strip()
        comp = r.get_field("ses_component").strip()
        if comp and comp not in comps:
            out.append(Finding(r.claim_id, "ses-component-unknown", r.claim, f"'{comp}' is not in the SES vocabulary: {sorted(comps)}"))
        if cc == "causal-attribution" and not r.get_field("identification_strategy").strip():
            out.append(Finding(r.claim_id, "causal-without-identification", r.claim,
                               "causal attribution declared with no identification strategy (design, comparison, mechanism evidence)."))
        if not st:
            continue
        if st not in types:
            out.append(Finding(r.claim_id, "source-type-unknown", r.claim, f"'{st}' is not in the source registry: {sorted(types)}"))
            continue
        t = types[st]
        if cc and cc not in t["can_support"]:
            out.append(Finding(r.claim_id, "construct-mismatch", r.claim,
                               f"a '{st}' source measures {t['measures']}; it cannot support a claim of class '{cc}' on its own. It supports: {', '.join(t['can_support'])}."))
        if t["requires_sampling_frame"] and not r.get_field("sampling_frame").strip():
            out.append(Finding(r.claim_id, "sampling-frame-missing", r.claim,
                               f"'{st}' needs a stated sampling frame (who, how selected, how many) to say whom the claim is about."))
        if t["requires_participation_record"] and not r.get_field("participation_record").strip():
            out.append(Finding(r.claim_id, "participation-not-recorded", r.claim,
                               f"'{st}' involves people's knowledge or meanings; no record of who participated in design, consent, and in validating the interpretation."))
    groups: dict[str, list[ClaimRecord]] = defaultdict(list)
    for r in claims:
        g = r.get_field("integration_group").strip()
        if g:
            groups[g].append(r)
    for g, members in groups.items():
        kinds = {m.get_field("source_type").strip() for m in members if m.get_field("source_type").strip()}
        if len(kinds) < 2:
            if len(kinds) == 1 and len(members) > 1:
                out.append(Finding(g, "single-source-type-in-group", ", ".join(sorted(kinds)),
                                   "the group is described as integration but all claims use one source type."))
            continue
        for m in members:
            lg = m.get_field("integration_logic").strip()
            if not lg:
                out.append(Finding(m.claim_id, "integration-logic-missing", m.claim,
                                   f"claim is part of group '{g}' combining {sorted(kinds)}, with no declared logic (one of {sorted(logics)})."))
            elif lg not in logics:
                out.append(Finding(m.claim_id, "integration-logic-unknown", m.claim, f"'{lg}' is not one of {sorted(logics)}."))
    return out


def ses_coverage(claims: Iterable[ClaimRecord]) -> dict:
    """Which SES components have evidence, from which source types. A component with one source
    type is not triangulated; a component with none is a gap. A vocabulary aid, not a requirement."""
    reg = source_registry()
    cov: dict[str, set] = {c: set() for c in reg["ses_components"]}
    for r in claims:
        c, st = r.get_field("ses_component").strip(), r.get_field("source_type").strip()
        if c in cov and st:
            cov[c].add(st)
    return {c: sorted(v) for c, v in cov.items()}
