"""Run the guardrail skills as a sequential audit of a document, with a tamper-evident record.

For each stage the SKILL.md is given to the model as the system prompt. Every stage output is
written to the hash-chained ledger together with the model id, the SHA-256 of the exact skill
file used and of the prompt, so a later reader can tell which skill version produced which
assessment. The audit is advisory: it never edits the document and never blocks anything.
The final ledger event states that human validation is pending.

Optionally runs the mechanical consistency lint (consistency.py) if claim records are given.

PASSO A PASSO (PT)
  Etapa 1. Escolha o provedor: --provider anthropic (pago) ou openai-compatible com --base-url (modelo local, gratuito).
  Etapa 2. python -m tropic_ai audit documento.md --model M --ledger L.jsonl --report R.md --domain legal
  Etapa 3. Cada skill roda em sequência com a saída das anteriores; a de consistência por último. O prompt e o hash do SKILL.md usado ficam no ledger.
  Etapa 4. Leia o relatório como aviso: a auditoria nunca edita o documento nem bloqueia.
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional, Sequence

from .consistency import Finding, lint_document
from .ledger import ClaimRecord, Ledger

Completer = Callable[[Optional[str], str], str]

STAGE_ORDER = (
    "question-frame-audit",
    "evidence-commensurability",
    "cross-discipline-bridge",
    "proof-chain-integrity",
    "heuristic-proof-boundary",
    "cross-section-consistency",  # always last: needs the classifications of the earlier stages
)


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@dataclass
class StageResult:
    skill: str
    skill_sha256: str
    prompt_sha256: str
    response: str


@dataclass
class AuditResult:
    document_sha256: str
    model: str
    stages: list[StageResult] = field(default_factory=list)
    lint_findings: list[Finding] = field(default_factory=list)


def build_stage_prompt(skill: str, document: str, previous: Sequence[StageResult], max_prev_chars: int) -> str:
    prev = ""
    if previous:
        blocks = [f"### Output of {p.skill}\n{p.response[:max_prev_chars]}" for p in previous]
        prev = "\n\nPREVIOUS AUDIT STAGES (for context; do not repeat them):\n" + "\n\n".join(blocks)
    return (
        f"Apply the {skill} skill to the document below. Return the structured assessment the skill "
        "specifies. If the skill does not apply to this document, say so and explain why in one or two "
        "sentences instead of forcing an assessment."
        f"{prev}\n\n<document>\n{document}\n</document>"
    )


def run_audit(document: str, skills_root: str | Path, complete: Completer, ledger: Ledger, model: str,
              skills: Optional[Sequence[str]] = None, claims: Optional[Sequence[ClaimRecord]] = None,
              max_prev_chars: int = 6000, actor: str = "tropic-ai-audit",
              domain: Optional[str] = None) -> AuditResult:
    """``domain`` (e.g. "legal") runs that pack's domain skill before the final consistency stage.

    Domain skills are read from the pack directory; guardrail skills from ``skills_root``.
    """
    from .domains import load_profile
    order = list(STAGE_ORDER)
    dirs = {s: Path(skills_root) / s for s in STAGE_ORDER}
    if domain:
        prof = load_profile(domain)
        for sk in [s for s in prof.skills if s not in STAGE_ORDER]:
            if sk not in prof.skill_paths:
                raise ValueError(f"domain '{domain}' lists skill '{sk}' but no SKILL.md was found for it")
            order.insert(order.index("cross-section-consistency"), sk)
            dirs[sk] = prof.skill_paths[sk]
    chosen = [s for s in order if skills is None or s in skills]
    unknown = set(skills or []) - set(order)
    if unknown:
        raise ValueError(f"unknown skills: {sorted(unknown)}")
    result = AuditResult(document_sha256=sha256(document), model=model)
    ledger.append("audit_start", {"document_sha256": result.document_sha256, "model": model,
                                  "skills": chosen, "domain": domain or "tropical"}, actor)
    for skill in chosen:
        skill_text = (dirs[skill] / "SKILL.md").read_text(encoding="utf-8")
        prompt = build_stage_prompt(skill, document, result.stages, max_prev_chars)
        response = complete(skill_text, prompt)
        st = StageResult(skill, sha256(skill_text), sha256(prompt), response)
        result.stages.append(st)
        ledger.append("audit_stage", {"skill": skill, "skill_sha256": st.skill_sha256, "model": model,
                                      "prompt_sha256": st.prompt_sha256, "response": response}, actor)
    if claims:
        result.lint_findings = lint_document(claims, document)
        ledger.append("mechanical_lint", {"findings": [f.__dict__ for f in result.lint_findings]}, actor)
    ledger.append("audit_complete", {"document_sha256": result.document_sha256,
                                     "human_validation": "pending"}, actor)
    return result


def render_audit_report(result: AuditResult) -> str:
    out = ["# Guardrail audit (advisory)", "",
           f"- Document SHA-256: `{result.document_sha256}`",
           f"- Model: `{result.model}`",
           "- Status: **human validation pending.** Nothing in this report is a decision.", ""]
    for s in result.stages:
        out += [f"## {s.skill}", f"_skill file SHA-256 `{s.skill_sha256[:12]}`_", "", s.response.strip(), ""]
    if result.lint_findings:
        out += ["## Mechanical consistency lint", ""]
        out += [f"- **{f.label}** ({f.claim_id}): {f.reason}\n  > {f.sentence}" for f in result.lint_findings]
        out.append("")
    return "\n".join(out)
