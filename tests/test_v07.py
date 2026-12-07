import json
from tropic_ai import ClaimRecord, EpistemicStatus, Ledger, load_profile
from tropic_ai.registry import current_effect, effect_label, record_evaluation, skill_status
from tropic_ai.rocrate import export_crate


def judged(scores_c, scores_a, skill="s"):
    rows = []
    for i, (c, a) in enumerate(zip(scores_c, scores_a)):
        for cond, sc in (("C", c), ("A", a)):
            rows.append({"skill": skill, "case_id": f"k{i}", "condition": cond, "score": sc,
                         "judgement": {"expected_match": None}})
    return rows


def test_review_status():
    p = load_profile("legal")
    assert p.review_status() == "unreviewed"
    from dataclasses import replace
    q = replace(p, last_reviewed="2026-01-10")
    assert q.review_status(today="2026-06-01") == "current"
    assert q.review_status(today="2027-06-01") == "outdated"


def test_effect_labels():
    assert effect_label({"mean_diff": 0.3, "ci95": (0.1, 0.5)}) == "effect-measured"
    assert effect_label({"mean_diff": 0.0, "ci95": (-0.2, 0.2)}) == "no-measured-effect"
    assert effect_label({"mean_diff": -0.3, "ci95": (-0.5, -0.1)}) == "harmful-measured"
    assert effect_label({"mean_diff": None, "ci95": (None, None)}) == "not-evaluated"


def test_registry_and_skill_hash(tmp_path):
    sd = tmp_path / "skills" / "s"; sd.mkdir(parents=True); (sd / "SKILL.md").write_text("v1", encoding="utf-8")
    reg = Ledger(tmp_path / "reg.jsonl")
    rows = judged([0.9, 0.8, 0.9, 0.85, 0.95], [0.3, 0.4, 0.2, 0.35, 0.3])
    e = record_evaluation(reg, rows, "s", sd, "model-x", "judge-y")
    assert e["payload"]["effect"] == "effect-measured"
    assert current_effect(reg, "s", "model-x", sd) == "effect-measured"
    (sd / "SKILL.md").write_text("v2", encoding="utf-8")  # skill changed after evaluation
    assert current_effect(reg, "s", "model-x", sd) == "not-evaluated"
    assert current_effect(reg, "s", "other-model", sd) == "not-evaluated"
    assert skill_status(reg)[0]["model"] == "model-x" and reg.verify()[0]


def test_ro_crate(tmp_path):
    led = Ledger(tmp_path / "l.jsonl")
    led.record_claim(ClaimRecord(claim_id="c", claim="x", status=EpistemicStatus("conjectured")), actor="a")
    sk = tmp_path / "gr" / "alpha"; sk.mkdir(parents=True); (sk / "SKILL.md").write_text("s", encoding="utf-8")
    out = export_crate(tmp_path / "l.jsonl", tmp_path / "crate", skills_root=tmp_path / "gr")
    doc = json.loads((out / "ro-crate-metadata.json").read_text(encoding="utf-8"))
    ids = {g["@id"] for g in doc["@graph"]}
    assert {"ro-crate-metadata.json", "./", "ledger.jsonl", "prov.jsonld", "skills/alpha.SKILL.md"} <= ids
    root = next(g for g in doc["@graph"] if g["@id"] == "./")
    assert root["tropic:ledgerHead"] == led.head()
