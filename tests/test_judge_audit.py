import csv
import hashlib
import json
from pathlib import Path

import pytest

from tropic_ai import ClaimRecord, EpistemicStatus, Ledger, evals, judge
from tropic_ai.audit import STAGE_ORDER, render_audit_report, run_audit
from tropic_ai.cli import main

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "guardrails"
BRIDGE = SKILLS / "cross-discipline-bridge"


def judge_all_met(system, prompt):
    n = len(judge.normalize_assertions(evals.load_cases(BRIDGE)[0]))
    return json.dumps({"assertions": [{"index": i, "met": True, "evidence": "x"} for i in range(n)],
                       "expected_match": True, "notes": ""})


def make_responses(tmp_path, model="gen-model", conditions=("A", "C")):
    out = tmp_path / "resp.jsonl"
    for c in conditions:
        evals.run(BRIDGE, c, lambda s, p: "resp", out, limit=1, model=model)
    return out


def test_judge_scores_and_is_blind_to_condition(tmp_path):
    seen = []

    def spy(system, prompt):
        seen.append(prompt)
        return judge_all_met(system, prompt)

    resp = make_responses(tmp_path)
    out = tmp_path / "judged.jsonl"
    assert judge.judge_responses(resp, SKILLS, spy, out, "judge-model") == 2
    rows = judge.read_jsonl(out)
    assert all(r["score"] == 1.0 for r in rows)
    assert seen[0] == seen[1]  # same case and same response text: condition never reaches the judge


def test_judge_must_differ_from_generator(tmp_path):
    resp = make_responses(tmp_path, model="same")
    with pytest.raises(ValueError):
        judge.judge_responses(resp, SKILLS, judge_all_met, tmp_path / "j.jsonl", "same")
    assert judge.judge_responses(resp, SKILLS, judge_all_met, tmp_path / "j.jsonl", "same", allow_same_judge=True) == 2


def test_judge_is_resumable(tmp_path):
    resp = make_responses(tmp_path)
    out = tmp_path / "j.jsonl"
    judge.judge_responses(resp, SKILLS, judge_all_met, out, "judge-model")
    assert judge.judge_responses(resp, SKILLS, judge_all_met, out, "judge-model") == 0


def test_unparseable_judgement_is_counted_not_guessed(tmp_path):
    resp = make_responses(tmp_path, conditions=("A",))
    out = tmp_path / "j.jsonl"
    judge.judge_responses(resp, SKILLS, lambda s, p: "not json at all", out, "judge-model")
    rows = judge.read_jsonl(out)
    assert rows[0]["score"] is None
    agg = judge.aggregate(rows)[0]
    assert agg["n_unparseable"] == 1 and agg["mean_assertions_met"] is None


def test_unjudged_assertions_count_as_not_met():
    j = judge.parse_judgement(json.dumps({"assertions": [{"index": 0, "met": True}], "expected_match": None}), 4)
    assert j["ok"] and judge.score_judgement(j) == 0.25


def test_aggregate_and_report(tmp_path):
    rows = [{"skill": "s", "condition": "A", "score": v, "judgement": {"expected_match": None}} for v in (0.0, 0.5, 1.0)]
    agg = judge.aggregate(rows)[0]
    assert agg["mean_assertions_met"] == pytest.approx(0.5) and agg["ci95"][0] <= 0.5 <= agg["ci95"][1]
    assert "unvalidated" in judge.render_report([agg])


def test_kappa_known_values():
    assert judge.cohens_kappa([True, False, True], [True, False, True]) == 1.0
    assert judge.cohens_kappa([True, True, False, False], [True, False, False, False]) == pytest.approx(0.5)


def test_human_sample_is_blind_and_agreement_roundtrips(tmp_path):
    resp = make_responses(tmp_path)
    judged = tmp_path / "j.jsonl"
    judge.judge_responses(resp, SKILLS, judge_all_met, judged, "judge-model")
    rows = judge.read_jsonl(judged)
    csv_path = tmp_path / "h.csv"
    assert judge.export_human_sample(rows, SKILLS, 10, csv_path) == 2
    text = csv_path.read_text(encoding="utf-8")
    assert "condition" not in text.split("\n", 1)[0]
    data = list(csv.DictReader(csv_path.open(encoding="utf-8")))
    for d in data:
        d["human_met"] = json.dumps([True] * len(json.loads(d["assertions"])))
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=data[0].keys()); w.writeheader(); w.writerows(data)
    ag = judge.agreement(rows, csv_path)
    assert ag["percent_agreement"] == 1.0 and ag["n"] > 0


def fake_stage(system, prompt):
    return "assessment"


def test_audit_records_every_stage_and_is_advisory(tmp_path):
    led = Ledger(tmp_path / "audit.jsonl")
    doc = "O padrão decisório de datacenters reproduz o das hidrelétricas."
    claim = ClaimRecord(claim_id="c1", claim="x", status=EpistemicStatus.SUPPORTED_BY_ANALOGY,
                        anchor="padrão decisório de datacenters")
    res = run_audit(doc, SKILLS, fake_stage, led, "audit-model", claims=[claim])
    assert [s.skill for s in res.stages] == list(STAGE_ORDER) and STAGE_ORDER[-1] == "cross-section-consistency"
    assert led.verify() == (True, None)
    events = [json.loads(l)["type"] for l in (tmp_path / "audit.jsonl").read_text().splitlines()]
    assert events == ["audit_start"] + ["audit_stage"] * 6 + ["mechanical_lint", "audit_complete"]
    first = json.loads((tmp_path / "audit.jsonl").read_text().splitlines()[1])["payload"]
    skill_bytes = (SKILLS / "question-frame-audit" / "SKILL.md").read_bytes()
    assert first["skill_sha256"] == hashlib.sha256(skill_bytes).hexdigest()
    assert any(f.label == "identity-from-analogy" for f in res.lint_findings)
    report = render_audit_report(res)
    assert "human validation pending" in report and "identity-from-analogy" in report


def test_audit_subset_unknown_skill_and_previous_stage_context(tmp_path):
    prompts = []

    def spy(system, prompt):
        prompts.append(prompt)
        return "out-" + str(len(prompts))

    led = Ledger(tmp_path / "a.jsonl")
    res = run_audit("doc", SKILLS, spy, led, "m", skills=["evidence-commensurability", "cross-section-consistency"])
    assert [s.skill for s in res.stages] == ["evidence-commensurability", "cross-section-consistency"]
    assert "out-1" in prompts[1] and "out-1" not in prompts[0]
    with pytest.raises(ValueError):
        run_audit("doc", SKILLS, spy, led, "m", skills=["nope"])


def test_cli_report_and_human_sample(tmp_path, capsys):
    resp = make_responses(tmp_path)
    judged = tmp_path / "j.jsonl"
    judge.judge_responses(resp, SKILLS, judge_all_met, judged, "judge-model")
    main(["report", str(judged)])
    assert "Assertions met" in capsys.readouterr().out
    main(["human-sample", str(judged), "--skills-root", str(SKILLS), "-k", "1", "--out", str(tmp_path / "h.csv")])
    assert (tmp_path / "h.csv").exists()


def test_paired_difference_averages_runs_within_case_first():
    rows = []
    for case, a_scores, c_scores in (("k1", (0.0, 0.0), (1.0, 1.0)), ("k2", (0.5, 0.5), (1.0, 0.5)), ("k3", (0.0,), (0.5,))):
        for cond, scores in (("A", a_scores), ("C", c_scores)):
            for i, sc in enumerate(scores):
                rows.append({"skill": "s", "case_id": case, "condition": cond, "run": i, "score": sc,
                             "judgement": {"expected_match": None}})
    d = judge.paired_difference(rows, "s", "C", "A")
    assert d["n_cases"] == 3 and d["mean_diff"] == pytest.approx((1.0 + 0.25 + 0.5) / 3)
    assert judge.paired_difference(rows, "s", "C", "B")["n_cases"] == 0
