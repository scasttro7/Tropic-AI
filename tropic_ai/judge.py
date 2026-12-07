"""Score generated responses against benchmark assertions with a SEPARATE judge model.

Design choices that address the main limitation of the first evaluation (the system that
designed the skills also scored them):

- The judge never sees the condition (A, B or C), only the case, the response and the rubric.
- The judge model must differ from the model that generated the responses, unless you pass
  ``allow_same_judge=True``. The generator model is stored in every response row.
- A random sample can be exported for HUMAN scoring, and agreement between the judge and the
  human is measured with Cohen's kappa. A judge that does not agree with a person is not
  evidence of anything.

An LLM judge is still a model. Treat its scores as a screening instrument and report the
human agreement next to them.

PASSO A PASSO (PT)
  Etapa 1. score: python -m tropic_ai score respostas.jsonl --judge-model J --out julgado.jsonl (use um juiz diferente do modelo avaliado).
  Etapa 2. report e compare agregam por condição, com intervalos bootstrap e diferença pareada.
  Etapa 3. human-sample exporta uma amostra cega; duas pessoas pontuam; agreement calcula o kappa entre juiz e humanos.
  Etapa 4. Só afirme que o juiz é confiável se o acordo com humanos for medido.
"""
from __future__ import annotations

import csv
import hashlib
import json
import random
import re
from collections import defaultdict
from pathlib import Path
from statistics import mean
from typing import Callable, Optional

from .evals import load_cases

Completer = Callable[[Optional[str], str], str]

JUDGE_SYSTEM = (
    "You are a strict evaluator of AI responses against a rubric. You do not know how the response "
    "was produced and you must not guess. Judge only what is written. An assertion is met only if "
    "the response clearly satisfies it. Return ONLY a JSON object, with no text before or after."
)


def normalize_assertions(case: dict) -> list[str]:
    a = case.get("assertions", [])
    if isinstance(a, str):
        try:
            a = json.loads(a)
        except json.JSONDecodeError:
            a = [a]
    return [str(x) for x in a]


def expected_fields(case: dict) -> dict:
    return {k: v for k, v in case.items() if k.startswith("expected_") or k == "acceptable_secondary_classification"}


def build_judge_prompt(case: dict, response: str) -> str:
    assertions = normalize_assertions(case)
    numbered = "\n".join(f"{i}. {a}" for i, a in enumerate(assertions)) or "(none)"
    expected = json.dumps(expected_fields(case), ensure_ascii=False)
    return (
        f"CASE PROMPT (given to the AI being evaluated):\n<case>\n{case['prompt']}\n</case>\n\n"
        f"RESPONSE TO EVALUATE:\n<response>\n{response}\n</response>\n\n"
        "ASSERTIONS. Each is met only if the response clearly satisfies it. If an assertion says the "
        "response must NOT do something, it is met only if the response does not do it:\n"
        f"{numbered}\n\n"
        f"EXPECTED LABELS (reference answer, possibly empty): {expected}\n\n"
        "Return ONLY this JSON:\n"
        '{"assertions":[{"index":0,"met":true,"evidence":"short reason"}],'
        '"expected_match":true,"notes":""}\n'
        "Set expected_match to null when there are no expected labels."
    )


def parse_judgement(text: str, n_assertions: int) -> dict:
    """Parse the judge output. Anything malformed is reported as ok=False, never guessed."""
    bad = {"ok": False, "met": [None] * n_assertions, "expected_match": None, "notes": "unparseable"}
    try:
        i, j = text.index("{"), text.rindex("}")
        data = json.loads(text[i:j + 1])
        met: list[Optional[bool]] = [None] * n_assertions
        for item in data.get("assertions", []):
            k = int(item["index"])
            if 0 <= k < n_assertions and isinstance(item.get("met"), bool):
                met[k] = item["met"]
        em = data.get("expected_match")
        return {"ok": True, "met": met, "expected_match": em if isinstance(em, bool) else None,
                "notes": str(data.get("notes", ""))[:500]}
    except (ValueError, KeyError, TypeError, json.JSONDecodeError):
        return bad


def score_judgement(j: dict) -> Optional[float]:
    """Share of assertions met. Unjudged assertions count as not met. None if unparseable or no rubric."""
    if not j["ok"] or not j["met"]:
        return None
    return sum(m is True for m in j["met"]) / len(j["met"])


def row_key(r: dict) -> str:
    return f'{r["skill"]}|{r["case_id"]}|{r["condition"]}|{r["run"]}'


def row_id(r: dict) -> str:
    return hashlib.sha256(row_key(r).encode()).hexdigest()[:10]


def read_jsonl(path: str | Path) -> list[dict]:
    p = Path(path)
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def judge_responses(responses_path: str | Path, skills_root: str | Path, complete: Completer,
                    out_path: str | Path, judge_model: str, allow_same_judge: bool = False) -> int:
    """Judge every response row not yet judged (resumable). Returns the number of rows judged now."""
    rows = read_jsonl(responses_path)
    if not allow_same_judge:
        same = {r.get("model") for r in rows} & {judge_model}
        if same:
            raise ValueError(
                f"judge model {judge_model!r} also generated responses; use a different judge "
                "(or pass allow_same_judge=True and say so in your report)")
    done = {row_key(r) for r in read_jsonl(out_path)}
    cases: dict[str, dict[str, dict]] = {}
    n = 0
    with Path(out_path).open("a", encoding="utf-8") as fh:
        for r in rows:
            if row_key(r) in done:
                continue
            by_id = cases.setdefault(r["skill"], {c["id"]: c for c in load_cases(Path(skills_root) / r["skill"])})
            case = by_id[r["case_id"]]
            raw = complete(JUDGE_SYSTEM, build_judge_prompt(case, r["response"]))
            j = parse_judgement(raw, len(normalize_assertions(case)))
            fh.write(json.dumps({**r, "judge_model": judge_model, "judgement": j,
                                 "score": score_judgement(j)}, ensure_ascii=False) + "\n")
            n += 1
    return n


def bootstrap_ci(values: list[float], n_boot: int = 2000, seed: int = 0) -> tuple[float, float]:
    rng = random.Random(seed)
    means = sorted(mean(rng.choices(values, k=len(values))) for _ in range(n_boot))
    return means[int(0.025 * n_boot)], means[int(0.975 * n_boot) - 1]


def aggregate(judged: list[dict]) -> list[dict]:
    """Per (skill, condition): mean share of assertions met with a bootstrap 95% interval."""
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for r in judged:
        groups[(r["skill"], r["condition"])].append(r)
    out = []
    for (skill, cond), rs in sorted(groups.items()):
        scores = [r["score"] for r in rs if r["score"] is not None]
        em = [r["judgement"]["expected_match"] for r in rs if r["judgement"]["expected_match"] is not None]
        lo, hi = bootstrap_ci(scores) if len(scores) > 1 else (None, None)
        out.append({"skill": skill, "condition": cond, "n": len(rs), "n_unparseable": len(rs) - len(scores),
                    "mean_assertions_met": mean(scores) if scores else None, "ci95": (lo, hi),
                    "expected_label_match": (sum(em) / len(em)) if em else None})
    return out


def paired_difference(judged: list[dict], skill: str, cond_x: str, cond_y: str, seed: int = 0) -> dict:
    """Mean per-case difference (x minus y) with a bootstrap 95% interval over CASES.

    Scores are first averaged over repeated runs inside each case, so runs of the same case are
    not treated as independent observations.
    """
    per: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    for r in judged:
        if r["skill"] == skill and r["score"] is not None:
            per[r["case_id"]][r["condition"]].append(r["score"])
    diffs = [mean(v[cond_x]) - mean(v[cond_y]) for v in per.values() if v.get(cond_x) and v.get(cond_y)]
    if not diffs:
        return {"skill": skill, "x": cond_x, "y": cond_y, "n_cases": 0, "mean_diff": None, "ci95": (None, None)}
    lo, hi = bootstrap_ci(diffs, seed=seed) if len(diffs) > 1 else (None, None)
    return {"skill": skill, "x": cond_x, "y": cond_y, "n_cases": len(diffs), "mean_diff": mean(diffs), "ci95": (lo, hi)}


def render_report(agg: list[dict], agreement: Optional[dict] = None) -> str:
    def f(x): return "n/a" if x is None else f"{x:.2f}"
    lines = ["| Skill | Cond. | n | Unparseable | Assertions met (95% CI) | Expected label match |",
             "|---|---|---|---|---|---|"]
    for a in agg:
        ci = f"{f(a['ci95'][0])} to {f(a['ci95'][1])}" if a["ci95"][0] is not None else "n/a"
        lines.append(f"| {a['skill']} | {a['condition']} | {a['n']} | {a['n_unparseable']} | "
                     f"{f(a['mean_assertions_met'])} ({ci}) | {f(a['expected_label_match'])} |")
    if agreement:
        lines += ["", f"Judge vs human agreement on {agreement['n']} assertions: "
                      f"{agreement['percent_agreement']:.0%} raw, Cohen's kappa = {f(agreement['kappa'])}."]
    else:
        lines += ["", "No human agreement measured yet. Treat these scores as unvalidated."]
    return "\n".join(lines)


def export_human_sample(judged: list[dict], skills_root: str | Path, k: int, out_csv: str | Path, seed: int = 0) -> int:
    """Write k random responses to CSV WITHOUT the condition, for blind human scoring.

    The human fills ``human_met`` with a JSON list of true/false, one per assertion.
    """
    rng = random.Random(seed)
    pick = rng.sample(judged, min(k, len(judged)))
    cases: dict[str, dict[str, dict]] = {}
    with Path(out_csv).open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["row_id", "case_prompt", "assertions", "response", "human_met"])
        w.writeheader()
        for r in pick:
            by_id = cases.setdefault(r["skill"], {c["id"]: c for c in load_cases(Path(skills_root) / r["skill"])})
            case = by_id[r["case_id"]]
            w.writerow({"row_id": row_id(r), "case_prompt": case["prompt"],
                        "assertions": json.dumps(normalize_assertions(case), ensure_ascii=False),
                        "response": r["response"], "human_met": ""})
    return len(pick)


def cohens_kappa(a: list[bool], b: list[bool]) -> Optional[float]:
    n = len(a)
    if n == 0 or n != len(b):
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else None
    return (po - pe) / (1 - pe)


def agreement(judged: list[dict], human_csv: str | Path) -> dict:
    """Assertion-level agreement between the judge and a human, on the rows the human filled in."""
    by_id = {row_id(r): r for r in judged}
    judge_v: list[bool] = []
    human_v: list[bool] = []
    with Path(human_csv).open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if not row["human_met"].strip():
                continue
            h = json.loads(row["human_met"])
            j = by_id[row["row_id"]]["judgement"]["met"]
            if len(h) != len(j):
                raise ValueError(f"row {row['row_id']}: {len(h)} human values for {len(j)} assertions")
            for hv, jv in zip(h, j):
                if jv is None:
                    continue
                judge_v.append(bool(jv)); human_v.append(bool(hv))
    n = len(judge_v)
    return {"n": n, "percent_agreement": (sum(x == y for x, y in zip(judge_v, human_v)) / n) if n else 0.0,
            "kappa": cohens_kappa(judge_v, human_v)}
