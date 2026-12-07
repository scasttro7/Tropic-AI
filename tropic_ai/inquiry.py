"""Inquiry cycle: hypothesis -> consequences -> tests (confirming or falsifying) -> belief update,
and an assertion budget that caps how strongly a claim may be stated given the evidence recorded.

Idea (Peirce, Popper): a proposal (abduction) earns standing only by deriving consequences and
exposing them to tests that could have failed. A machine that only looks for confirmation
accumulates false beliefs; so the record separates confirming tests from falsifying ones.

PASSO A PASSO (PT)
  Etapa 1. Registre a afirmação no ledger (record_claim). Ela é a hipótese (modo de inferência: abdução, se veio de um modelo).
  Etapa 2. add_consequence(ledger, claim_id, "se for verdade, devemos observar...", refuting_observation="se observarmos..., ela cai").
  Etapa 3. record_test(ledger, claim_id, consequence_id, design="falsifying" ou "confirming", outcome="survived"/"refuted"/"inconclusive", verifier=..., model_id=...).
           "falsifying" = teste que poderia ter derrubado a hipótese (previsão arriscada, caso fora da amostra, busca de contraexemplo).
  Etapa 4. inquiry_report(ledger) mostra, por afirmação: o teto de força permitido pelas evidências, se há sobreafirmação,
           quantas verificações independentes existem e se só houve confirmação.
  Etapa 5. python -m tropic_ai inquiry LEDGER  (ou check --budget para incluir o teto na quarentena).

HONEST LIMITS
- The ceilings below are a proposed convention, not a validated scale. Tune them with domain experts.
- Tests count only if recorded AFTER the latest version of the claim (like human validation).
- "Independent" here means a different kind of verifier or a different model id; it does not prove
  independence of data or method. Record method and data in the test payload and review them.
- Statuses above empirically-replicated (verified-computationally, proven) are outside this budget.
"""
from __future__ import annotations

from typing import Optional

from .ledger import STATUS_RANK, EpistemicStatus, Ledger

CEILING_RULES = (
    ("unresolved refutation", EpistemicStatus.UNKNOWN),
    ("no tests recorded", EpistemicStatus.CONJECTURED),
    ("only confirming or inconclusive tests", EpistemicStatus.SUPPORTED_BY_HEURISTIC),
    ("one surviving falsifying test", EpistemicStatus.EMPIRICALLY_SUPPORTED),
    ("two surviving falsifying tests from two independent verifiers", EpistemicStatus.EMPIRICALLY_REPLICATED),
)
FORMAL = {EpistemicStatus.VERIFIED_COMPUTATIONALLY, EpistemicStatus.PROVEN_CONDITIONALLY, EpistemicStatus.PROVEN}
DESIGNS = ("confirming", "falsifying")
OUTCOMES = ("survived", "refuted", "inconclusive")


def add_consequence(ledger: Ledger, claim_id: str, text: str, refuting_observation: str = "",
                    actor: str = "unknown", consequence_id: Optional[str] = None) -> str:
    """Record a testable consequence of a claim and what observation would count against it."""
    cid = consequence_id or f"{claim_id}-k{sum(1 for e in ledger._entries() if e['type'] == 'consequence' and e['payload']['claim_id'] == claim_id) + 1}"
    ledger.append("consequence", {"claim_id": claim_id, "consequence_id": cid, "text": text,
                                  "refuting_observation": refuting_observation}, actor)
    return cid


def record_test(ledger: Ledger, claim_id: str, consequence_id: str, design: str, outcome: str,
                verifier: str, verifier_kind: str = "human", model_id: str = "", method: str = "",
                data: str = "", note: str = "") -> dict:
    if design not in DESIGNS:
        raise ValueError(f"design must be one of {DESIGNS}")
    if outcome not in OUTCOMES:
        raise ValueError(f"outcome must be one of {OUTCOMES}")
    return ledger.append("test", {"claim_id": claim_id, "consequence_id": consequence_id, "design": design,
                                  "outcome": outcome, "verifier": verifier, "verifier_kind": verifier_kind,
                                  "model_id": model_id, "method": method, "data": data, "note": note}, verifier)


def _gather(ledger: Ledger) -> dict[str, dict]:
    """Per claim, the consequences and tests recorded after its latest version."""
    cur: dict[str, dict] = {}
    for e in ledger._entries():
        p = e["payload"]
        if e["type"] == "claim":
            cur[p["claim_id"]] = {"declared": p.get("status", "unknown"), "consequences": [], "tests": []}
        elif e["type"] == "consequence" and p["claim_id"] in cur:
            cur[p["claim_id"]]["consequences"].append(p)
        elif e["type"] == "test" and p["claim_id"] in cur:
            cur[p["claim_id"]]["tests"].append(p)
    return cur


def _independence(tests: list[dict]) -> int:
    keys = set()
    for t in tests:
        if t["verifier_kind"] == "model":
            keys.add(("model", t.get("model_id") or t["verifier"]))
        else:
            keys.add((t["verifier_kind"], t["verifier"]))
    return len(keys)


def ceiling_for(tests: list[dict]) -> tuple[EpistemicStatus, str]:
    if any(t["outcome"] == "refuted" for t in tests):
        return CEILING_RULES[0][1], CEILING_RULES[0][0]
    survived = [t for t in tests if t["outcome"] == "survived"]
    if not survived:
        return CEILING_RULES[1][1], CEILING_RULES[1][0]
    fals = [t for t in survived if t["design"] == "falsifying"]
    if not fals:
        return CEILING_RULES[2][1], CEILING_RULES[2][0]
    if len(fals) >= 2 and _independence(fals) >= 2:
        return CEILING_RULES[4][1], CEILING_RULES[4][0]
    return CEILING_RULES[3][1], CEILING_RULES[3][0]


def inquiry_report(ledger: Ledger) -> dict:
    rows = []
    for cid, d in _gather(ledger).items():
        declared = EpistemicStatus(d["declared"])
        ceil, why = ceiling_for(d["tests"])
        tests = d["tests"]
        fals = [t for t in tests if t["design"] == "falsifying"]
        conf = [t for t in tests if t["design"] == "confirming"]
        flags = []
        # statuses that claim test-based support (heuristic and above, below formal) are capped
        over = (declared not in FORMAL and STATUS_RANK[declared] >= STATUS_RANK[EpistemicStatus.SUPPORTED_BY_HEURISTIC]
                and STATUS_RANK[declared] > STATUS_RANK[ceil])
        if over:
            flags.append("over-asserted")
        if len(tests) >= 2 and not fals:
            flags.append("confirmation-only")
        if any(t["outcome"] == "refuted" for t in tests):
            flags.append("unresolved-refutation")
        if declared in FORMAL:
            flags.append("outside-budget:needs-formal-check")
        rows.append({"claim_id": cid, "declared": declared.value, "ceiling": ceil.value, "ceiling_reason": why,
                     "consequences": len(d["consequences"]), "tests": len(tests), "falsifying": len(fals),
                     "confirming": len(conf), "independent_verifiers": _independence(tests) if tests else 0,
                     "flags": flags})
    n = len(rows)
    over_n = sum(1 for r in rows if "over-asserted" in r["flags"])
    return {"claims": rows, "over_assertion_rate": (over_n / n) if n else None}


def budget_reasons(ledger: Ledger) -> dict[str, list[str]]:
    """Reasons per claim, for the quarantine report (opt-in: ``check --budget``)."""
    out: dict[str, list[str]] = {}
    for r in inquiry_report(ledger)["claims"]:
        rs = []
        if "over-asserted" in r["flags"]:
            rs.append(f"over-asserted: declared {r['declared']}, evidence recorded supports at most {r['ceiling']} ({r['ceiling_reason']})")
        if "confirmation-only" in r["flags"]:
            rs.append("only confirming tests recorded; no test that could have refuted the claim")
        if "unresolved-refutation" in r["flags"]:
            rs.append("a recorded test refuted this claim; revise it (record a new version) before relying on it")
        out[r["claim_id"]] = rs
    return out
