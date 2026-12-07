import json
from pathlib import Path

import pytest

from tropic_ai import ClaimRecord, EpistemicStatus, Ledger, lint_document
from tropic_ai import evals

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ["question-frame-audit", "evidence-commensurability", "cross-discipline-bridge",
          "proof-chain-integrity", "heuristic-proof-boundary", "cross-section-consistency"]


def rec(**kw):
    base = dict(claim_id="c1", claim="x", status=EpistemicStatus.SUPPORTED_BY_ANALOGY)
    base.update(kw)
    return ClaimRecord(**base)


def test_missing_fields_reported_not_filled():
    r = rec(source="s", data="d")
    assert "method" in r.missing_fields() and "source" not in r.missing_fields()


def test_ledger_chain_and_tamper_detection(tmp_path):
    led = Ledger(tmp_path / "l.jsonl")
    led.record_claim(rec(), "sabrina", ts="2026-12-07T00:00:00+00:00")
    led.record_human_validation("c1", "sabrina", ts="2026-12-07T00:01:00+00:00")
    assert led.verify() == (True, None)
    assert led.claims()["c1"].human_validated
    lines = (tmp_path / "l.jsonl").read_text().splitlines()
    lines[0] = lines[0].replace("supported-by-analogy", "proven")
    (tmp_path / "l.jsonl").write_text("\n".join(lines) + "\n")
    assert led.verify() == (False, 0)


def test_claim_is_not_validated_without_a_validation_event(tmp_path):
    led = Ledger(tmp_path / "l.jsonl")
    led.record_claim(rec(human_validated=True), "model")
    assert led.claims()["c1"].human_validated is False


def test_field_failure_reproduz_is_flagged():
    c = rec(anchor="padrão decisório de datacenters")
    text = "O padrão decisório de datacenters reproduz o das hidrelétricas amazônicas."
    labels = [f.label for f in lint_document([c], text)]
    assert "identity-from-analogy" in labels


def test_corrected_wording_is_not_flagged():
    c = rec(anchor="padrão decisório de datacenters")
    text = "O padrão decisório de datacenters mostra isomorfismo estrutural com o das hidrelétricas."
    assert lint_document([c], text) == []


def test_inflation_and_causal_flags():
    c1 = rec(claim_id="c2", status=EpistemicStatus.EMPIRICALLY_SUPPORTED, anchor="o índice")
    c2 = rec(claim_id="c3", status=EpistemicStatus.EMPIRICALLY_SUPPORTED, relation="associational", anchor="a pressão")
    text = "Os dados provam que o índice cresceu. A pressão antrópica causa a perda de biomassa."
    labels = {(f.claim_id, f.label) for f in lint_document([c1, c2], text)}
    assert ("c2", "inflation") in labels and ("c3", "causal-from-correlational") in labels


def test_proof_status_may_use_proof_language():
    c = rec(status=EpistemicStatus.PROVEN, anchor="o teorema")
    assert lint_document([c], "O teorema prova que existem infinitos primos.") == []


@pytest.mark.parametrize("skill", SKILLS)
def test_all_benchmark_files_load(skill):
    cases = evals.load_cases(ROOT / "guardrails" / skill)
    assert len(cases) > 0 and all("prompt" in c for c in cases)


def test_runner_with_fake_completer(tmp_path):
    seen = []

    def fake(system, prompt):
        seen.append(system)
        return "ok"

    skill = ROOT / "guardrails" / "cross-discipline-bridge"
    out = tmp_path / "r.jsonl"
    assert evals.run(skill, "A", fake, out, limit=2) == 2
    assert evals.run(skill, "C", fake, out, limit=1) == 1
    assert seen[0] is None and "cross-discipline-bridge" in seen[2]
    rows = [json.loads(l) for l in out.read_text().splitlines()]
    assert rows[0]["condition"] == "A" and rows[2]["condition"] == "C"
    with pytest.raises(ValueError):
        evals.run(skill, "B", fake, out)
