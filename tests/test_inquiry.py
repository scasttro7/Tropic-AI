import pytest
from tropic_ai import ClaimRecord, EpistemicStatus, Ledger, load_profile, quarantine_report
from tropic_ai.inquiry import add_consequence, budget_reasons, inquiry_report, record_test


def mk(tmp_path, status="empirically-supported"):
    led = Ledger(tmp_path / "l.jsonl")
    led.record_claim(ClaimRecord(claim_id="h", claim="X explains Y", status=EpistemicStatus(status), domain="statistics-design"), actor="a")
    return led


def row(led):
    return inquiry_report(led)["claims"][0]


def test_no_tests_caps_at_conjectured_and_flags_over_assertion(tmp_path):
    r = row(mk(tmp_path))
    assert r["ceiling"] == "conjectured" and "over-asserted" in r["flags"]


def test_honest_weak_labels_not_flagged(tmp_path):
    assert "over-asserted" not in row(mk(tmp_path, "widely-believed"))["flags"]
    assert "over-asserted" not in row(mk(tmp_path, "conjectured"))["flags"]


def test_confirmation_only_is_capped_and_flagged(tmp_path):
    led = mk(tmp_path)
    k = add_consequence(led, "h", "Y rises with X", "Y flat with X")
    record_test(led, "h", k, "confirming", "survived", "ana")
    record_test(led, "h", k, "confirming", "survived", "bia")
    r = row(led)
    assert r["ceiling"] == "supported-by-heuristic" and "confirmation-only" in r["flags"] and "over-asserted" in r["flags"]


def test_falsifying_test_raises_ceiling(tmp_path):
    led = mk(tmp_path)
    k = add_consequence(led, "h", "out-of-sample Y rises", "no rise")
    record_test(led, "h", k, "falsifying", "survived", "ana")
    r = row(led)
    assert r["ceiling"] == "empirically-supported" and "over-asserted" not in r["flags"]


def test_replicated_needs_two_independent_verifiers(tmp_path):
    led = mk(tmp_path, "empirically-replicated")
    k = add_consequence(led, "h", "c")
    record_test(led, "h", k, "falsifying", "survived", "m1", verifier_kind="model", model_id="same")
    record_test(led, "h", k, "falsifying", "survived", "m2", verifier_kind="model", model_id="same")
    assert "over-asserted" in row(led)["flags"]  # same model counts once
    record_test(led, "h", k, "falsifying", "survived", "ana", verifier_kind="human")
    assert "over-asserted" not in row(led)["flags"]


def test_refutation_drops_ceiling(tmp_path):
    led = mk(tmp_path)
    k = add_consequence(led, "h", "c")
    record_test(led, "h", k, "falsifying", "refuted", "ana")
    r = row(led)
    assert r["ceiling"] == "unknown" and "unresolved-refutation" in r["flags"]


def test_tests_reset_when_claim_is_revised(tmp_path):
    led = mk(tmp_path)
    k = add_consequence(led, "h", "c")
    record_test(led, "h", k, "falsifying", "survived", "ana")
    led.record_claim(ClaimRecord(claim_id="h", claim="X explains Y better", status=EpistemicStatus("empirically-supported"), domain="statistics-design"), actor="a")
    assert row(led)["tests"] == 0


def test_invalid_design(tmp_path):
    led = mk(tmp_path)
    with pytest.raises(ValueError):
        record_test(led, "h", "k", "maybe", "survived", "ana")


def test_budget_in_quarantine_is_opt_in(tmp_path):
    led = mk(tmp_path)
    p = load_profile("statistics-design")
    assert not any("over-asserted" in r for r in quarantine_report(led, p)["h"])
    assert any("over-asserted" in r for r in quarantine_report(led, p, budget=True)["h"])
    assert led.verify()[0]
