"""Quarantine and shadow mode.

Quarantine: a claim is held until a person validates it. A claim is quarantined if its chain
is incomplete for its domain, if any mechanical finding targets it, or if its status is one of
the weak statuses. Release is only a ``human_validation`` event recorded AFTER the latest
version of the claim; re-recording a claim resets its validation.

``gate`` is for irreversible actions (submitting, publishing, acting on a legal or clinical
conclusion). It raises ``Quarantined`` unless the claim was validated by a person.

Shadow mode: ``shadow_review`` runs every mechanical check, writes the advisories to the
ledger, and returns them. It never raises, never edits and never blocks. Use it first to see
what the framework would have flagged before letting it gate anything.

PASSO A PASSO (PT)
  Etapa 1. mechanical_findings(...) junta as checagens mecânicas do pacote (regras, consistência, escala e período, fontes).
  Etapa 2. quarantine_report(ledger, perfil) lista afirmações em quarentena e o motivo.
  Etapa 3. gate(ledger, claim_id, perfil) lança Quarantined se alguém tentar usar uma afirmação não validada numa ação irreversível.
  Etapa 4. shadow_review(...) só registra avisos, sem bloquear nada: use primeiro para ver o efeito antes de ligar o bloqueio.
"""
from __future__ import annotations

from typing import Iterable, Optional

from .commensurability import check_integration
from .integration import check_source_integration
from .consistency import Finding, lint_document
from .domains import DomainProfile, apply_rules
from .ledger import ClaimRecord, EpistemicStatus, Ledger

WEAK = {EpistemicStatus.CONJECTURED, EpistemicStatus.UNKNOWN, EpistemicStatus.WIDELY_BELIEVED,
        EpistemicStatus.SUPPORTED_BY_ANALOGY, EpistemicStatus.FALSE}


class Quarantined(RuntimeError):
    pass


def mechanical_findings(claims: list[ClaimRecord], profile: DomainProfile, narrative: str = "") -> list[Finding]:
    f = apply_rules(claims, profile)
    if narrative:
        f += lint_document(claims, narrative)
    if profile.name == "tropical":
        f += check_integration(claims)
        f += check_source_integration(claims)
    return f


def quarantine_report(ledger: Ledger, profile: DomainProfile, narrative: str = "",
                      budget: bool = False) -> dict[str, list[str]]:
    """``budget=True`` also applies the assertion budget of inquiry.py (opt-in)."""
    claims = ledger.claims()
    extra = {}
    if budget:
        from .inquiry import budget_reasons
        extra = budget_reasons(ledger)
    findings = mechanical_findings(list(claims.values()), profile, narrative)
    out: dict[str, list[str]] = {}
    for cid, rec in claims.items():
        reasons = [f"{f.label}: {f.reason}" for f in findings
                   if f.claim_id == cid or cid in f.claim_id.split("|")]
        reasons += extra.get(cid, [])
        if rec.status in WEAK:
            reasons.append(f"weak status: {rec.status.value}")
        if not rec.human_validated:
            reasons.append("no human validation yet")
        out[cid] = reasons
    return out


def gate(ledger: Ledger, claim_id: str, profile: DomainProfile, narrative: str = "") -> None:
    """Raise Quarantined unless a person validated this version of the claim and nothing else blocks it."""
    claims = ledger.claims()
    if claim_id not in claims:
        raise Quarantined(f"{claim_id}: not in the ledger")
    if not claims[claim_id].human_validated:
        raise Quarantined(f"{claim_id}: no human validation for the latest version")
    blocking = [r for r in quarantine_report(ledger, profile, narrative)[claim_id]
                if not r.startswith(("weak status", "no human validation"))]
    if blocking:
        raise Quarantined(f"{claim_id}: unresolved findings: {blocking}")


def shadow_review(ledger: Ledger, profile: DomainProfile, narrative: str = "",
                  actor: str = "tropic-ai-shadow") -> list[Finding]:
    claims = list(ledger.claims().values())
    findings = mechanical_findings(claims, profile, narrative)
    ledger.append("shadow_advisory", {"domain": profile.name, "maturity": profile.maturity,
                                      "findings": [f.__dict__ for f in findings],
                                      "enforced": False}, actor)
    return findings
