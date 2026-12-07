"""Evaluation registry: which skill version was measured on which model, when, and with what effect.

Models change fast. A skill that helped one model may do nothing, or harm, on the next. This
registry keeps an append-only, hash-chained record (the same Ledger) of every evaluation, so a
skill can be marked "no measured effect" instead of being kept by inertia.

PASSO A PASSO (PT)
  Etapa 1. Rode as condições A e C (run), pontue com juiz separado (score) e obtenha o arquivo julgado.
  Etapa 2. python -m tropic_ai eval-record julgado.jsonl --skill NOME --skills-root guardrails --model M --judge J --registry registro.jsonl
           Isso grava modelo, data, hash do SKILL.md, n de casos e a diferença pareada C menos A com intervalo.
  Etapa 3. python -m tropic_ai skill-status registro.jsonl  mostra, por skill e modelo, o efeito medido:
           effect-measured, no-measured-effect, harmful-measured ou not-evaluated.
  Etapa 4. Reavalie a cada modelo novo. Skill marcada no-measured-effect deve ser revista ou aposentada.

HONEST LIMITS: the effect label depends on the bootstrap interval over cases (few cases give wide
intervals, usually "no-measured-effect" even when a small effect exists). Absence of a measured
effect is not proof of no effect. The judge may be wrong; record human agreement when you have it.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Optional

from .judge import paired_difference
from .ledger import Ledger


def skill_hash(skill_dir: str | Path) -> str:
    p = Path(skill_dir) / "SKILL.md"
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ""


def effect_label(diff: dict) -> str:
    if not diff or diff.get("mean_diff") is None:
        return "not-evaluated"
    lo, hi = diff["ci95"]
    if lo is None:
        return "no-measured-effect"  # a single case cannot show an effect
    if lo > 0:
        return "effect-measured"
    if hi < 0:
        return "harmful-measured"
    return "no-measured-effect"


def record_evaluation(registry: Ledger, judged: list[dict], skill: str, skill_dir: str | Path, model: str,
                      judge_model: str, date: Optional[str] = None, human_kappa: Optional[float] = None,
                      treated: str = "C", baseline: str = "A", actor: str = "tropic-ai") -> dict:
    d = paired_difference(judged, skill, treated, baseline)
    payload = {"skill": skill, "skill_sha256": skill_hash(skill_dir), "model": model, "judge_model": judge_model,
               "n_cases": d["n_cases"], "mean_diff": d["mean_diff"], "ci95": list(d["ci95"]),
               "treated": treated, "baseline": baseline, "human_kappa": human_kappa, "effect": effect_label(d)}
    return registry.append("evaluation", payload, actor, ts=(date + "T00:00:00+00:00") if date else None)


def skill_status(registry: Ledger) -> list[dict]:
    """Latest evaluation per (skill, model); a new skill hash means the earlier one no longer applies."""
    latest: dict[tuple, dict] = {}
    for e in registry._entries():
        if e["type"] == "evaluation":
            p = e["payload"]
            latest[(p["skill"], p["model"])] = {**p, "ts": e["ts"]}
    return sorted(latest.values(), key=lambda r: (r["skill"], r["model"]))


def current_effect(registry: Ledger, skill: str, model: str, skill_dir: str | Path) -> str:
    """Effect label for the skill as it is now: if the SKILL.md changed since the evaluation, not-evaluated."""
    for r in skill_status(registry):
        if r["skill"] == skill and r["model"] == model:
            return r["effect"] if r["skill_sha256"] == skill_hash(skill_dir) else "not-evaluated"
    return "not-evaluated"
