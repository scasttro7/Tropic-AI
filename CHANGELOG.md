# Changelog

## 0.8.0
- Evaluation registry (`registry.py`): model, date, SKILL.md hash and measured effect per skill; commands `eval-record` and `skill-status`; a changed skill hash resets the effect to not-evaluated.
- Packs gain `last_reviewed` and `reviewers`; `review_status()` returns unreviewed, current or outdated (12 months); shown in `domains`.
- RO-Crate export (`export-crate`), with SHA-256 per file and the ledger head.
- `docs/artigo/ROTEIRO_DO_ARTIGO.md`: article outline, literature-review protocol and a draft comparison matrix (to be verified).

## 0.7.0
- `tropic_ai/inquiry.py`: inquiry cycle (consequences, confirming vs falsifying tests, refutation), assertion budget (ceiling on status by recorded evidence), independent-verifier count; CLI `inquiry LEDGER` and `check --budget`.
- New experimental pack `inquiry-refutation` (rules, SKILL.md, 5 cases incl. a negative control).
- `docs/ESTADO_DA_ARTE.md`: wider survey (Brazil, USA, China, Germany, OpenAI, Anthropic) and what it changes.

## 0.6.0
- New experimental packs: `statistics-design`, `economics-policy`, `ethics-data-sovereignty` (rules, SKILL.md, 5 cases each incl. a negative control), parity-tested in the browser version.
- `python -m tropic_ai export LEDGER --out prov.jsonld`: ledger as W3C PROV-O JSON-LD (minimal mapping).
- `docs/ESTADO_DA_ARTE.md`: related work, gaps, and a plan against obsolescence.

## 0.5.0
- Languages: German, Arabic and Mandarin added to the consistency verb lists, sentence splitting (including 。！？ and ؟), the browser port and one legal rule (parity-tested). Written by a non-native author; native review needed.
- Empty jurisdiction stubs for ten BRICS+ countries (RU, IN, CN, ZA, EG, ET, IR, AE, ID, SA), each with questions for a local expert; no legal content yet.
- Legal: sub-skill `legal-decision-audit` (confronts a decision with legislation in force, sumulas, qualified precedents and hierarchy of norms), jurisdiction profiles (`jurisdictions/BR.json`, `TEMPLATE.json`), five new rules (decision without norm check, sumula or Tema without number, binding force without category, no overruling check), 6 cases incl. a negative control. Experimental; needs review by a lawyer.
- Bioinformatics disease lenses that extend the base pack: `bioinformatics-oncology`, `bioinformatics-neurodegeneration`, `bioinformatics-tropical-disease` (rules, SKILL.md, 4 cases each incl. a negative control). Experimental.
- Tropical: source registry, `check_source_integration`, `ses_coverage`, new chain fields and sub-skill `ses-source-integration` (community perception, social representations, participation, integration logic), 6 cases.
- Core: `extends` for lens packs, sub-skills per pack, rule conditions `claim_not_regex`, `field_equals`, `field_matches`, and a core rule for abduction presented as tested (Peirce).
- Browser version updated and parity-tested for all new rules.
- `docs/FUNDAMENTOS_TEORICOS.md`: theoretical foundations (Peirce, Toulmin, Pearl, Kelsen/Hart, social representations, Ostrom, Tengo), with verified and to-verify references.

## 0.4.0
- New experimental pack: natural-products (drug discovery from tropical biodiversity, with provenance and access / benefit-sharing checks), 6 cases incl. a negative control.
- Universal model connector: `--provider openai-compatible --base-url ...` (Ollama, LM Studio, vLLM, hosted); standard library only, free with local models.
- Serverless browser version (`docs/web/index.html`), parity-tested against the Python reference.
- Rules and verb lists in Spanish, French and Indonesian in addition to Portuguese and English.
- Dossier PDFs (PT, EN), GitHub/Zenodo guide, collaboration guide with e-mail templates, one-page testing guide, scoring sheet template, REVIEWERS.md.

## 0.3.0
- General core + domain packs: tropical, bioinformatics, molecular-biology, legal (the last three experimental, unreviewed by domain experts).
- ClaimRecord gains `domain` and `extra` for domain-specific chain fields; `missing_fields(profile)`.
- Ed25519-signed ledger entries (`pip install tropic-ai[sign]`), `Ledger.head()`, `verify(require_signatures, trusted_keys)`.
- Quarantine, `gate()` for irreversible actions, and shadow mode that logs advisories without blocking.
- Mechanical scale and period commensurability check.
- Domain skills (`bioinformatics`, `molecular-biology`, `legal`) and 18 benchmark cases with negative controls.
- CLI: `domains`, `keygen`, `check`, `ledger`; `audit --domain`.
- 51 tests.

## 0.2.0
- Ledger, consistency lint, benchmark runner, independent judge, sequential audit, Experiment 01 protocol.
