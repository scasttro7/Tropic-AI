import json
from tropic_ai import ClaimRecord, EpistemicStatus, Ledger, load_profile
from tropic_ai.domains import apply_rules
from tropic_ai.evals import load_cases
from tropic_ai.export import export


def rec(domain, claim, **kw):
    st = kw.pop("status", "empirically-supported")
    return ClaimRecord(claim_id="c", claim=claim, status=EpistemicStatus(st), domain=domain, **kw)


def labels(domain, r):
    return {f.label for f in apply_rules([r], load_profile(domain))}


def test_new_packs_have_five_cases():
    for n in ("statistics-design", "economics-policy", "ethics-data-sovereignty"):
        assert len(load_cases(load_profile(n).pack_dir)) == 5


def test_statistics_rules():
    assert "significance-without-effect-size" in labels("statistics-design", rec("statistics-design", "difference was significant (p < 0.01)"))
    r = rec("statistics-design", "difference was significant (p < 0.01)", extra={"effect_size_or_ci": "d=0.4 [0.1,0.7]", "n": "40", "unit_of_replication": "plot"})
    assert not labels("statistics-design", r) - {"many-tests-no-correction"}
    assert "no-effect-from-nonsignificance" in labels("statistics-design", rec("statistics-design", "no difference between groups"))


def test_economics_rules():
    assert "policy-effect-without-identification" in labels("economics-policy", rec("economics-policy", "the program reduces deforestation"))
    assert "cost-benefit-without-discounting" in labels("economics-policy", rec("economics-policy", "cost-benefit is positive"))
    assert "additionality-without-baseline" in labels("economics-policy", rec("economics-policy", "avoided deforestation credits are additional"))


def test_ethics_rules():
    r = rec("ethics-data-sovereignty", "traditional knowledge about plants was recorded")
    assert "community-knowledge-without-consent" in labels("ethics-data-sovereignty", r)
    r2 = rec("ethics-data-sovereignty", "traditional knowledge about plants was recorded", extra={"consent_basis": "assembly minutes"})
    assert "community-knowledge-without-consent" not in labels("ethics-data-sovereignty", r2)


def test_prov_export(tmp_path):
    led = Ledger(tmp_path / "l.jsonl")
    led.record_claim(rec("statistics-design", "x"), actor="sabrina")
    led.record_human_validation("c", validator="revisor", note="ok")
    out = tmp_path / "p.jsonld"
    n = export(tmp_path / "l.jsonl", out)
    doc = json.loads(out.read_text(encoding="utf-8"))
    kinds = {g["@type"] for g in doc["@graph"]}
    assert n == len(doc["@graph"]) and {"prov:Entity", "prov:Activity", "prov:Agent"} <= kinds
