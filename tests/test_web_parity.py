"""The browser port must agree with the Python reference on the same inputs."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from tropic_ai import ClaimRecord, EpistemicStatus, load_profile
from tropic_ai.governance import mechanical_findings

ROOT = Path(__file__).resolve().parents[1]
pytestmark = pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")

CASES = [
    ("bioinformatics", [dict(claim_id="c1", claim="940 genes were differentially expressed", status="empirically-supported")], ""),
    ("bioinformatics", [dict(claim_id="c1", claim="genes expresados diferencialmente", status="empirically-supported",
                             extra={"multiple_testing": "BH"})], ""),
    ("molecular-biology", [dict(claim_id="c1", claim="TF1 regulates G2", status="empirically-supported", relation="associational")], ""),
    ("legal", [dict(claim_id="c1", claim="Súmula 331 do TST firmou entendimento vinculante", status="empirically-supported", relation="obiter-dictum")], ""),
    ("natural-products", [dict(claim_id="c1", claim="A casca cura a malária", status="supported-by-heuristic", relation="traditional-use")], ""),
    ("tropical", [dict(claim_id="a", claim="x", status="empirically-supported", scale="30 m", period="2015-2020"),
                  dict(claim_id="b", claim="y", status="empirically-supported", scale="50 km", period="2023")], ""),
    ("tropical", [dict(claim_id="a", claim="x", status="empirically-supported", scale="indivíduo"),
                  dict(claim_id="b", claim="y", status="empirically-supported", scale="bioma", extra={"bridge": "multilevel"})], ""),
    ("tropical", [dict(claim_id="m", claim="x", status="supported-by-analogy", anchor="o padrão decisório")],
     "O padrão decisório de datacenters reproduz o das hidrelétricas. Os dados provam que o padrão decisório existe."),
    ("legal", [dict(claim_id="c1", claim="A Súmula vinculante e o Tema de repercussão geral firmaram a decisão do acórdão", status="empirically-supported", relation="binding")], ""),
    ("legal", [dict(claim_id="c1", claim="Decisão cita Súmula 331", status="empirically-supported", relation="binding", extra={"norm_text_checked_on": "2026-12-01", "precedent_level": "TST", "distinguishing_or_overruling": "checked"})], ""),
    ("bioinformatics-oncology", [dict(claim_id="c1", claim="optimal cutoff separates high vs low expression of a prognostic biomarker in TCGA", status="empirically-supported", relation="associational")], ""),
    ("bioinformatics-neurodegeneration", [dict(claim_id="c1", claim="therapy improves patients", status="empirically-supported", relation="associational", extra={"model_system": "transgenic mice"})], ""),
    ("bioinformatics-tropical-disease", [dict(claim_id="c1", claim="kelch13 variant gives resistance", status="empirically-supported", relation="genotype-phenotype-inferred")], ""),
    ("bioinformatics", [dict(claim_id="c1", claim="x", status="empirically-supported", extra={"inference_mode": "abduction"})], ""),
    ("tropical", [dict(claim_id="s1", claim="78% of residents say forest degraded", status="empirically-supported", extra={"source_type": "household-survey", "claim_class": "biophysical-state", "integration_group": "g"}),
                  dict(claim_id="s2", claim="inventory", status="empirically-supported", extra={"source_type": "field-inventory", "claim_class": "causal-attribution", "integration_group": "g", "ses_component": "nonsense"})], ""),
    ("tropical", [dict(claim_id="z", claim="x", status="supported-by-analogy", relation="associational", anchor="森林退化")],
     "森林退化导致收入下降。数据证明森林退化与贫困完全相同。森林退化等同于贫困！"),
    ("tropical", [dict(claim_id="d", claim="x", status="supported-by-analogy", relation="associational", anchor="Waldverlust")],
     "Der Waldverlust verursacht sinkende Einkommen. Waldverlust beweist das. Waldverlust ist identisch mit dem Muster."),
    ("tropical", [dict(claim_id="a", claim="x", status="supported-by-analogy", relation="associational", anchor="الغابات")],
     "فقدان الغابات يسبب انخفاض الدخل. ويثبت أن الغابات تتراجع؟ الغابات هو نفسه النمط."),
    ("legal", [dict(claim_id="c1", claim="Das Urteil wendet § 1 an", status="empirically-supported", relation="binding")], ""),
    ("statistics-design", [dict(claim_id="c1", claim="many genes were significant (p < 0.05); no difference elsewhere", status="empirically-supported", relation="associational")], ""),
    ("economics-policy", [dict(claim_id="c1", claim="the program reduces deforestation by 2050; average per capita; cost-benefit REDD", status="empirically-supported")], ""),
    ("ethics-data-sovereignty", [dict(claim_id="c1", claim="traditional knowledge and genetic resource sequences, open data, coordinates, commercial product", status="empirically-supported")], ""),
    ("inquiry-refutation", [dict(claim_id="c1", claim="drought explains the decline because of 2019", status="empirically-supported")], ""),
    ("tropical", [dict(claim_id="f", claim="x", status="empirically-supported", relation="associational", anchor="la perte")],
     "La perte de forêt entraîne une baisse."),
]


def py_labels(domain, claims, narr):
    recs = [ClaimRecord(status=EpistemicStatus(c.pop("status")), domain=domain, **c) for c in map(dict, claims)]
    return sorted((f.claim_id, f.label) for f in mechanical_findings(recs, load_profile(domain), narr))


def js_labels(domain, claims, narr):
    prof = load_profile(domain)
    p = {"name": prof.name, "required_fields": list(prof.required_fields), "rules": list(prof.rules)}
    if prof.name == "tropical":
        from tropic_ai.integration import source_registry
        p["source_types"] = source_registry()
    script = (f"const T=require({json.dumps(str(ROOT / 'docs/web/tropic.js'))});"
              f"const r=T.check({json.dumps(p)},{json.dumps(claims)},{json.dumps(narr)});"
              "console.log(JSON.stringify(r.map(f=>[f.claim_id,f.label]).sort()));")
    out = subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True).stdout
    return sorted(map(tuple, json.loads(out)))


@pytest.mark.parametrize("domain,claims,narr", CASES)
def test_js_matches_python(domain, claims, narr):
    claims_js = [dict(c, relation=c.get("relation", "unspecified")) for c in claims]
    assert js_labels(domain, claims_js, narr) == py_labels(domain, claims, narr)


def test_built_page_is_self_contained():
    html = (ROOT / "docs/web/index.html").read_text(encoding="utf-8")
    assert "https://" not in html and "http://" not in html
    assert "fetch(" not in html and "XMLHttpRequest" not in html
