import json
import pytest

from tropic_ai import ClaimRecord, EpistemicStatus, Ledger, Quarantined, gate, list_domains, load_profile
from tropic_ai import evals, shadow_review, quarantine_report
from tropic_ai.commensurability import check_integration, parse_period, parse_scale
from tropic_ai.domains import apply_rules, PACKS_DIR
from tropic_ai.signing import Signer

S = EpistemicStatus


def rec(**kw):
    base = dict(claim_id="c1", claim="x", status=S.EMPIRICALLY_SUPPORTED)
    base.update(kw)
    return ClaimRecord(**base)


def labels(fs):
    return {f.label for f in fs}


# ---- packs ----
def test_four_packs_and_maturity():
    assert set(list_domains()) == {"tropical", "bioinformatics", "molecular-biology", "legal", "natural-products",
                                   "bioinformatics-oncology", "bioinformatics-neurodegeneration", "bioinformatics-tropical-disease",
                                   "statistics-design", "economics-policy", "ethics-data-sovereignty", "inquiry-refutation"}
    assert load_profile("tropical").maturity == "evaluated-limited"
    for n in ("bioinformatics", "molecular-biology", "legal", "natural-products", "bioinformatics-oncology",
              "bioinformatics-neurodegeneration", "bioinformatics-tropical-disease", "statistics-design",
              "economics-policy", "ethics-data-sovereignty", "inquiry-refutation"):
        assert load_profile(n).is_unreviewed


def test_unknown_domain():
    with pytest.raises(ValueError):
        load_profile("astrology")


@pytest.mark.parametrize("name", ["bioinformatics", "molecular-biology", "legal", "natural-products"])
def test_pack_has_skill_and_cases(name):
    assert (PACKS_DIR / name / "SKILL.md").read_text().startswith("---")
    cases = evals.load_cases(PACKS_DIR / name)
    assert len(cases) >= 6 and all(len(c["assertions"]) >= 3 for c in cases)
    assert any("negative control" in c["label"] for c in cases)


# ---- domain rules ----
def test_bio_significance_without_correction():
    p = load_profile("bioinformatics")
    r = rec(claim="940 genes were differentially expressed", domain="bioinformatics")
    assert "significance-without-correction" in labels(apply_rules([r], p))
    r.extra["multiple_testing"] = "BH FDR < 0.05"
    assert "significance-without-correction" not in labels(apply_rules([r], p))


def test_bio_homology_not_validated():
    p = load_profile("bioinformatics")
    r = rec(claim="gene is a laccase", relation="homology-inferred", domain="bioinformatics")
    assert "homology-labeled-as-validated" in labels(apply_rules([r], p))
    r.status = S.SUPPORTED_BY_HEURISTIC
    assert "homology-labeled-as-validated" not in labels(apply_rules([r], p))


def test_molbio_mechanism_from_association():
    p = load_profile("molecular-biology")
    r = rec(claim="TF1 regulates G2", relation="associational", domain="molecular-biology")
    assert "mechanism-from-association" in labels(apply_rules([r], p))
    r2 = rec(claim="TF1 is co-expressed with G2", relation="associational", domain="molecular-biology")
    assert "mechanism-from-association" not in labels(apply_rules([r2], p))


def test_molbio_direct_needs_rescue():
    p = load_profile("molecular-biology")
    r = rec(claim="P4 phosphorylates P5", relation="direct-mechanism", domain="molecular-biology")
    assert "direct-claim-without-rescue" in labels(apply_rules([r], p))
    r.extra["rescue_or_orthogonal"] = "in vitro kinase assay"
    assert "direct-claim-without-rescue" not in labels(apply_rules([r], p))


def test_legal_citation_without_source_and_obiter():
    p = load_profile("legal")
    r = rec(claim="REsp 1.764.321 established strict liability", relation="binding", domain="legal")
    assert "authority-cited-without-source" in labels(apply_rules([r], p))
    o = rec(claim="o tribunal firmou entendimento vinculante", relation="obiter-dictum", domain="legal")
    assert "obiter-presented-as-binding" in labels(apply_rules([o], p))
    full = rec(claim="Lei 8.078 art. 18", relation="statutory-text", domain="legal",
               source="planalto.gov.br/...", extra={"authority": "Lei 8.078/1990", "jurisdiction": "BR",
               "in_force_on": "2026-12-07", "holding_type": "text", "uncertainty": "none stated"})
    assert "vigencia-not-checked" not in labels(apply_rules([full], p))
    assert "authority-cited-without-source" not in labels(apply_rules([full], p))


def test_incomplete_chain_uses_domain_fields():
    p = load_profile("legal")
    r = rec(claim="x", domain="legal", source="s")
    miss = r.missing_fields(p)
    assert "authority" in miss and "jurisdiction" in miss and "scale" not in miss


# ---- commensurability ----
def test_parsers():
    assert parse_scale("30 m") == ("num", 30.0)
    assert parse_scale("1 km") == ("num", 1000.0)
    assert parse_scale("comunidade")[0] == "ord"
    assert parse_scale("whatever") is None
    assert parse_period("2015-2020") == (2015, 2020)
    assert parse_period("2019") == (2019, 2019)


def test_scale_and_period_mismatch():
    a = rec(claim_id="a", scale="30 m", period="2015-2020")
    b = rec(claim_id="b", scale="50 km", period="2023")
    ls = labels(check_integration([a, b]))
    assert "scale-mismatch" in ls and "period-mismatch" in ls


def test_bridge_declared_is_noted_not_hidden():
    a = rec(claim_id="a", scale="indivíduo")
    b = rec(claim_id="b", scale="bioma", extra={"bridge": "multilevel model"})
    fs = check_integration([a, b])
    assert fs and "bridge is declared" in fs[0].reason


def test_commensurable_pair_clean():
    a = rec(claim_id="a", scale="30 m", period="2015-2020")
    b = rec(claim_id="b", scale="10 m", period="2018-2022")
    assert check_integration([a, b]) == []


def test_unparsed_is_reported_not_guessed():
    a = rec(claim_id="a", scale="fine"); b = rec(claim_id="b", scale="coarse")
    assert labels(check_integration([a, b])) == {"scale-unparsed"}


# ---- signing ----
def test_signed_ledger_roundtrip_and_tamper(tmp_path):
    sg = Signer.generate()
    led = Ledger(tmp_path / "l.jsonl", sg)
    led.record_claim(rec(), "sabrina")
    led.record_human_validation("c1", "sabrina")
    assert led.verify(require_signatures=True) == (True, None)
    assert led.verify(trusted_keys={sg.public_hex}) == (True, None)
    assert led.verify(trusted_keys={"00" * 32}) == (False, 0)
    lines = (tmp_path / "l.jsonl").read_text().splitlines()
    e = json.loads(lines[0]); e["actor"] = "someone-else"
    lines[0] = json.dumps(e, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    (tmp_path / "l.jsonl").write_text("\n".join(lines) + "\n")
    assert led.verify() == (False, 0)


def test_signature_swap_detected(tmp_path):
    a, b = Signer.generate(), Signer.generate()
    led = Ledger(tmp_path / "l.jsonl", a)
    led.record_claim(rec(), "x")
    e = json.loads((tmp_path / "l.jsonl").read_text().splitlines()[0])
    e["pub"] = b.public_hex  # signature made by a, key claims b
    (tmp_path / "l.jsonl").write_text(json.dumps(e) + "\n")
    assert led.verify() == (False, 0)


def test_unsigned_rejected_when_required(tmp_path):
    led = Ledger(tmp_path / "l.jsonl")
    led.record_claim(rec(), "x")
    assert led.verify() == (True, None)
    assert led.verify(require_signatures=True) == (False, 0)


def test_key_file_is_private_and_not_overwritten(tmp_path):
    sg = Signer.generate(); path = tmp_path / "k"
    sg.save(path)
    assert oct(path.stat().st_mode & 0o777) == "0o600"
    assert Signer.load(path).public_hex == sg.public_hex
    with pytest.raises(FileExistsError):
        sg.save(path)


def test_head_changes_with_entries(tmp_path):
    led = Ledger(tmp_path / "l.jsonl")
    h0 = led.head(); led.record_claim(rec(), "x")
    assert led.head() != h0


# ---- quarantine and shadow ----
def test_quarantine_and_gate(tmp_path):
    p = load_profile("molecular-biology")
    led = Ledger(tmp_path / "l.jsonl")
    ok = rec(claim_id="ok", claim="P3 is required for migration in this line", relation="necessary",
             domain="molecular-biology", source="fig2", data="d", method="CRISPR",
             extra={"model_system": "MDA-MB-231", "controls": "NT guide", "n_replicates": "4 independent"},
             uncertainty="95% CI")
    led.record_claim(ok, "model")
    with pytest.raises(Quarantined):
        gate(led, "ok", p)  # no human validation yet
    led.record_human_validation("ok", "sabrina")
    gate(led, "ok", p)  # released
    led.record_claim(ok, "model")  # re-recording resets validation
    with pytest.raises(Quarantined):
        gate(led, "ok", p)


def test_gate_blocks_on_findings_even_if_validated(tmp_path):
    p = load_profile("molecular-biology")
    led = Ledger(tmp_path / "l.jsonl")
    bad = rec(claim_id="bad", claim="TF1 regulates G2", relation="associational", domain="molecular-biology")
    led.record_claim(bad, "model"); led.record_human_validation("bad", "sabrina")
    with pytest.raises(Quarantined):
        gate(led, "bad", p)


def test_shadow_mode_never_raises_and_logs(tmp_path):
    p = load_profile("legal")
    led = Ledger(tmp_path / "l.jsonl", Signer.generate())
    led.record_claim(rec(claim="Súmula 331 do TST", domain="legal", relation="binding"), "model")
    fs = shadow_review(led, p)
    assert fs
    entries = [json.loads(l) for l in (tmp_path / "l.jsonl").read_text().splitlines()]
    assert entries[-1]["type"] == "shadow_advisory" and entries[-1]["payload"]["enforced"] is False
    assert led.verify(require_signatures=True) == (True, None)
    assert quarantine_report(led, p)["c1"]


def test_tropical_quarantine_includes_commensurability(tmp_path):
    p = load_profile("tropical")
    led = Ledger(tmp_path / "l.jsonl")
    led.record_claim(rec(claim_id="a", scale="30 m", period="2015"), "m")
    led.record_claim(rec(claim_id="b", scale="50 km", period="2023"), "m")
    rep = quarantine_report(led, p)
    assert any("scale-mismatch" in r for r in rep["a"])


# ---- v0.4: natural products, multilingual, completer ----
def test_natural_products_rules():
    p = load_profile("natural-products")
    assert p.is_unreviewed and "abs_status" in p.required_fields
    trad = rec(claim="A casca cura a malária", relation="traditional-use", domain="natural-products")
    ls = labels(apply_rules([trad], p))
    assert {"traditional-use-as-efficacy", "traditional-knowledge-without-provenance"} <= ls
    ext = rec(claim="quercetin is responsible for the activity", relation="extract-activity", domain="natural-products")
    assert "extract-activity-attributed-to-compound" in labels(apply_rules([ext], p))
    hit = rec(claim="selective inhibitor of kinase K (docking -9.8)", relation="computational-prediction", domain="natural-products")
    assert "hit-without-counter-screen" in labels(apply_rules([hit], p))
    hit.extra["counter_screen"] = "PAINS filter + counter-assay"
    assert "hit-without-counter-screen" not in labels(apply_rules([hit], p))
    cand = rec(claim="promising drug candidate for Alzheimer", relation="compound-activity", domain="natural-products")
    assert "in-vitro-called-drug" in labels(apply_rules([cand], p))


def test_multilingual_lint():
    from tropic_ai import lint_document
    c = rec(claim_id="m", status=S.SUPPORTED_BY_ANALOGY, anchor="el patrón")
    assert "identity-from-analogy" in labels(lint_document([c], "El patrón es idéntico al de las represas."))
    c2 = rec(claim_id="f", status=S.EMPIRICALLY_SUPPORTED, anchor="la perte", relation="associational")
    assert "causal-from-correlational" in labels(lint_document([c2], "La perte de forêt entraîne une baisse du stock."))
    c3 = rec(claim_id="i", status=S.EMPIRICALLY_SUPPORTED, anchor="indeks itu")
    assert "inflation" in labels(lint_document([c3], "Data ini membuktikan bahwa indeks itu naik."))


def test_multilingual_pack_rules():
    p = load_profile("legal")
    r = rec(claim="Pasal 5 UU 32/2009 mengatur", domain="legal", relation="statutory-text")
    assert "authority-cited-without-source" in labels(apply_rules([r], p))
    b = load_profile("bioinformatics")
    r2 = rec(claim="genes expresados diferencialmente en el tratamiento", domain="bioinformatics")
    assert "significance-without-correction" in labels(apply_rules([r2], b))


def test_openai_compatible_completer_against_local_server():
    import threading
    from http.server import BaseHTTPRequestHandler, HTTPServer
    seen = {}

    class H(BaseHTTPRequestHandler):
        def do_POST(self):
            seen["path"] = self.path
            seen["body"] = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            out = json.dumps({"choices": [{"message": {"content": "resposta"}}]}).encode()
            self.send_response(200); self.send_header("Content-Length", str(len(out))); self.end_headers()
            self.wfile.write(out)

        def log_message(self, *a):
            pass

    srv = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        c = evals.make_completer("openai-compatible", "llama3", f"http://127.0.0.1:{srv.server_port}/v1")
        assert c("SYSTEM", "PROMPT") == "resposta"
        assert seen["path"] == "/v1/chat/completions"
        assert seen["body"]["messages"][0] == {"role": "system", "content": "SYSTEM"}
        assert c(None, "P") == "resposta" and seen["body"]["messages"][0]["role"] == "user"
    finally:
        srv.shutdown()
    with pytest.raises(ValueError):
        evals.make_completer("nope", "m")
