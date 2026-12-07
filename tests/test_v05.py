from tropic_ai import ClaimRecord, EpistemicStatus, load_profile
from tropic_ai.domains import apply_rules
from tropic_ai.integration import check_source_integration, ses_coverage
from tropic_ai.evals import load_cases


def rec(domain, claim, **kw):
    st = kw.pop("status", "empirically-supported")
    return ClaimRecord(claim_id="c", claim=claim, status=EpistemicStatus(st), domain=domain, **kw)


def labels(domain, r):
    return {f.label for f in apply_rules([r], load_profile(domain))}


def test_lens_extends_base():
    p = load_profile("bioinformatics-oncology")
    base = load_profile("bioinformatics")
    assert len(p.rules) > len(base.rules)
    assert "bioinformatics" in p.skill_paths and "bioinformatics-oncology" in p.skill_paths


def test_all_new_packs_have_negative_control_cases():
    for n in ("bioinformatics-oncology", "bioinformatics-neurodegeneration", "bioinformatics-tropical-disease"):
        assert len(load_cases(load_profile(n).pack_dir)) == 4


def test_legal_sumula_without_number():
    assert "sumula-without-number" in labels("legal", rec("legal", "A Súmula firmou o entendimento"))
    assert "sumula-without-number" not in labels("legal", rec("legal", "A Súmula 331 firmou o entendimento"))


def test_legal_decision_needs_norm_check():
    assert "decision-without-norm-check" in labels("legal", rec("legal", "A decisão aplicou o art. 5º"))
    r = rec("legal", "A decisão aplicou o art. 5º", extra={"norm_text_checked_on": "2026-12-01"})
    assert "decision-without-norm-check" not in labels("legal", r)


def test_core_abduction_rule():
    r = rec("bioinformatics", "x", extra={"inference_mode": "abduction"})
    assert "abduction-labeled-as-tested" in labels("bioinformatics", r)
    r2 = rec("bioinformatics", "x", extra={"inference_mode": "abduction", "tested_by": "knockout"})
    assert "abduction-labeled-as-tested" not in labels("bioinformatics", r2)


def test_oncology_cutpoint_and_driver():
    r = rec("bioinformatics-oncology", "optimal cutoff of gene G", relation="associational")
    assert "survival-cutpoint-without-validation" in labels("bioinformatics-oncology", r)
    r = rec("bioinformatics-oncology", "G is a driver", relation="associational")
    assert "driver-from-recurrence-alone" in labels("bioinformatics-oncology", r)


def test_neuro_model_to_human():
    r = rec("bioinformatics-neurodegeneration", "therapy for patients", extra={"model_system": "transgenic mice"})
    assert "animal-model-to-human" in labels("bioinformatics-neurodegeneration", r)


def test_tropical_disease_resistance():
    r = rec("bioinformatics-tropical-disease", "kelch13 resistance", relation="associational")
    assert "resistance-from-genotype-alone" in labels("bioinformatics-tropical-disease", r)


def test_source_integration_and_coverage():
    a = rec("tropical", "perception", extra={"source_type": "perception-survey", "claim_class": "biophysical-state"})
    f = {x.label for x in check_source_integration([a])}
    assert "construct-mismatch" in f and "sampling-frame-missing" in f
    cov = ses_coverage([rec("tropical", "x", extra={"source_type": "remote-sensing", "ses_component": "resource-system"})])
    assert any(v for v in cov.values())
