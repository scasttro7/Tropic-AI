# TROPIC-AI

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24944726.svg)](https://doi.org/10.5281/zenodo.24944726)

**A research line on auditable, AI-assisted scientific reasoning with heterogeneous evidence.**

Author: [Sabrina Castro da Silva](https://orcid.org/0009-0001-1961-1819), PhD candidate, PPGCASA/UFAM (Manaus, Brazil) · Lattes 3597462401044038

> **Status: research prototype in development.** The guardrail skills below are released for external testing. Results are preliminary and were scored by their own designer. Nothing here is validated yet.

## What TROPIC-AI is

TROPIC-AI is a line of work on how AI can support scientific reasoning when the evidence is heterogeneous (satellite data, field data, community perception, local ecological knowledge) while keeping four things explicit: **provenance, uncertainty, methodological traceability and human validation**.

Its working traceability chain is:

```
CLAIM → SOURCE → DATA → METHOD → SCALE → PERIOD → UNCERTAINTY → INTERPRETATION
```

and its working AI-for-Science loop is:

```
RETRIEVE → INTEGRATE → SYNTHESIZE → AUDIT → VALIDATE
```

The empirical base is [BIODATUM](https://github.com/scasttro7/Biodatum), a doctoral framework on socioecological resilience in Amazonian Sustainable Development Reserves.

## What is in this repository

| Component | Path | State |
|---|---|---|
| **Epistemological Guardrail Skills v0.2**: six skills that act as the epistemic-audit component of TROPIC-AI | [`guardrails/`](guardrails/) | External-testing release candidate |
| **Python tooling v0.8** (`tropic_ai/`): provenance ledger (hash-chained, optional signing), consistency lint (PT, EN, ES, FR, ID, DE, AR, ZH), domain packs, inquiry cycle (consequences, tests, refutation, assertion ceilings), evaluation registry, PROV-O and RO-Crate export, benchmark runner, independent judge, sequential audit | [`tropic_ai/`](tropic_ai/) | 108 automated tests with stub models; not yet run against a live model |
| Evaluation summary (results and limits) | [`docs/EVALUATION_SUMMARY.md`](docs/EVALUATION_SUMMARY.md) | Preliminary |
| Pre-registered protocol for the first experiment (judge validation, then ablation replication) | [`docs/EXPERIMENT_01_PROTOCOL.md`](docs/EXPERIMENT_01_PROTOCOL.md) | Written before any run |
| Methods one-pager | [`docs/Guardrail_Skills_OnePager.pdf`](docs/Guardrail_Skills_OnePager.pdf) | v0.2 |

**Not in this repository (still a proposal):** the wider evidence-integration pilot (an evidence cube with provenance and uncertainty, and an AI-assisted integration prototype). The guardrail skills themselves are instruction files for a language model, not Python programs; the Python code here supports them and does not implement the pilot.

## Python tooling

```bash
pip install -e ".[dev]"   # add ,api to call the Anthropic API
pytest
```

| Module | What it does | What it does not do |
|---|---|---|
| `ledger.py` | Claims with the traceability chain and a declared epistemic status, in an append-only JSONL ledger with a SHA-256 hash chain; human validation is a separate event, never an edit | Tamper evidence only: no trusted timestamp, no encryption, no identity check |
| `consistency.py` | Lexical first pass for skill 6 (PT and EN word lists) | Misses paraphrases and can flag harmless uses; does not replace the skill |
| `evals.py` | Generates responses for the benchmark cases under conditions A (none), B (one rule) and C (full skill) | Does not score |
| `judge.py` | Scores responses against each case's assertions with a **separate judge model** that never sees the condition, refuses to judge its own outputs by default, reports bootstrap 95% intervals, and exports a blind sample for **human scoring** with Cohen's kappa | A model judge is still a model: report the human agreement next to its scores |
| `audit.py` | Runs the six skills in order on a document; every stage output is written to the ledger with the model id and the SHA-256 of the exact skill file and prompt used; ends with "human validation pending" | Advisory only: it never edits, blocks or decides |

### Typical workflow

```bash
# 1. generate responses under each condition (generator model)
python -m tropic_ai run guardrails/cross-discipline-bridge --condition A --model GEN_MODEL --out resp.jsonl
python -m tropic_ai run guardrails/cross-discipline-bridge --condition C --model GEN_MODEL --out resp.jsonl
# 2. score with a different model
python -m tropic_ai score resp.jsonl --judge-model JUDGE_MODEL --out judged.jsonl
# 3. have a person score a blind sample, then measure agreement
python -m tropic_ai human-sample judged.jsonl -k 20 --out human.csv
python -m tropic_ai report judged.jsonl --human-csv human.csv
# 4. audit a document with the whole family
python -m tropic_ai audit draft.md --model GEN_MODEL --ledger audit.jsonl --report audit.md
```

Condition B needs `--rule "<constitutional rule text>"`. Model ids are never hard-coded.

```python
from tropic_ai import ClaimRecord, EpistemicStatus, lint_document

c = ClaimRecord(claim_id="c1", claim="Data centres follow the dam decision pattern",
                status=EpistemicStatus.SUPPORTED_BY_ANALOGY, anchor="decision pattern")
lint_document([c], "The decision pattern of data centres reproduces that of dams.")
# -> [Finding(label='identity-from-analogy', ...)]
```

**Honest status:** the tests use stub models. The API paths (`anthropic_completer`) have not been run end to end, and the judge prompt has not been validated against human scores yet. Do both before citing any number produced by this tooling.

## Beyond the tropics: domain packs (v0.3, experimental)

The core is domain-agnostic; each **domain pack** adds its own traceability chain, rules, skill and test cases. Packs for **bioinformatics** (plus oncology, neurodegeneration and tropical-disease lenses), **molecular biology**, **legal reasoning** (Brazil profile only; BRICS+ stubs empty), **statistics and design**, **economics and policy**, **ethics and data sovereignty**, and **inquiry and refutation** are included as *experimental*: written by a non-specialist and not yet reviewed by domain experts. See [docs/DOMAINS.md](docs/DOMAINS.md).

```bash
python -m tropic_ai domains
python -m tropic_ai keygen my.key                       # signing key, never commit
python -m tropic_ai check ledger.jsonl --domain legal --shadow --key my.key
python -m tropic_ai ledger ledger.jsonl --require-signatures
```

**Free to use, in any country.** Mechanical checks run offline with no AI, or in the browser page `docs/web/index.html` (nothing is uploaded). The skills are plain text files that can be pasted into any assistant. For model-based audits, `--provider openai-compatible --base-url http://localhost:11434/v1` runs against free local models (Ollama). A fifth pack, `natural-products` (drug discovery from tropical biodiversity, with provenance and benefit-sharing checks), is also experimental.

Start here: [theoretical foundations](docs/FUNDAMENTOS_TEORICOS.md) · [code guide (PT)](docs/GUIA_DO_CODIGO.md) · [state of the art](docs/ESTADO_DA_ARTE.md) · [domain packs](docs/DOMAINS.md) · [testing guide](docs/TESTING_GUIDE_1PAGE.md) · [how to collaborate](docs/COLABORACAO.md) · [GitHub and DOI guide](docs/GITHUB_GUIA.md).

New in v0.3 (see CHANGELOG.md for 0.4 to 0.8): signed ledger, quarantine for irreversible decisions, shadow mode, scale/period check. Not claimed: that this outperforms any other system. That needs the results of Experiment 01 and external testing.

## The guardrail skills in one table

| Skill | Gate | Protects against |
|---|---|---|
| `question-frame-audit` | Frame adequacy | Rigorous work on the wrong question |
| `evidence-commensurability` | Commensurability | False equivalence between evidence sources |
| `cross-discipline-bridge` | Structural isomorphism | False analogy between methodological solutions |
| `proof-chain-integrity` | Chain validity | Locally plausible but globally broken reasoning |
| `heuristic-proof-boundary` | Epistemic classification | Treating evidence as proof |
| `cross-section-consistency` | Document-level coherence (runs last) | Narrative that inflates or deflates its own declared classifications |

No skill produces a synthesis. Each returns a structured assessment, and the researcher makes the methodological decision. See [`guardrails/README.md`](guardrails/README.md) for the full description and deployment order.

## Help wanted: external testing

Independent evaluation is the largest gap. The protocol, tester matrix and adversarial variants are in [`guardrails/external-testing/`](guardrails/external-testing/). Testers from any discipline are welcome; please open an issue with your results, including false positives and false negatives.

## How to cite

See [`CITATION.cff`](CITATION.cff). DOI of release v0.8.0: [10.5281/zenodo.24944727](https://doi.org/10.5281/zenodo.24944727). DOI for all versions (always points to the latest): [10.5281/zenodo.24944726](https://doi.org/10.5281/zenodo.24944726). Cite the DOI of the exact version you used.

## Transparency

Documentation was prepared with AI assistance for structuring and formatting; the content was reviewed and validated by the author.

## License

Apache-2.0 (see the `LICENSE` file). Until that file is present in the repository, all rights are reserved by the author.

## New in 0.5.0
Decision audit for legal work, disease lenses for bioinformatics (cancer, neurodegeneration, tropical diseases), integration of diverse social-ecological sources, and a theoretical foundations document. See CHANGELOG.md and docs/FUNDAMENTOS_TEORICOS.md. New packs are experimental and have not been reviewed by domain experts.

## New in 0.6.0 to 0.8.0
Inquiry cycle (hypothesis, consequence, test, refutation) with assertion ceilings that cap how strongly a claim may be stated; evaluation registry (per model, date and skill hash); review status for packs; PROV-O and RO-Crate export; Mandarin, German and Arabic support. The ceilings are a proposed convention, not validated. Nothing here claims superiority over any other system. See CHANGELOG.md and docs/ESTADO_DA_ARTE.md.
