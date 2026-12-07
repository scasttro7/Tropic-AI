# Domain packs

TROPIC-AI v0.3 separates a **general core** from **domain packs**.

**Core (domain-agnostic):** the status vocabulary, the hash-chained and Ed25519-signed ledger, quarantine and shadow mode, the sequential audit, the benchmark runner, and the independent judge.

**A pack** supplies, for one domain: the traceability chain (which fields a claim needs), the relation vocabulary, lexical rules, an optional domain skill (`SKILL.md`), and benchmark cases (`evals/evals.json`).

| Pack | Maturity | Chain (beyond claim, source, data, method, uncertainty) | Domain skill | Cases |
|---|---|---|---|---|
| `tropical` | evaluated-limited | scale, period, interpretation | the six guardrail skills + scale/period check | 65 written (guardrails/), one skill ablated |
| `bioinformatics` | **experimental** | tool versions, reference build, parameters, seed, multiple testing | `bioinformatics` | 6 |
| `molecular-biology` | **experimental** | model system, controls, n replicates, reagent validation | `molecular-biology` | 6 |
| `natural-products` | **experimental** | taxon and voucher, traditional-knowledge provenance, access and benefit-sharing status, preparation, assay, controls, counter-screen, supply | `natural-products` | 6 |
| `legal` | **experimental** | authority, jurisdiction, date in force, hierarchy, holding type | `legal` | 6 |

## What "experimental" means

Written by the framework author, who is not a bioinformatician, a bench biologist or a lawyer. Rules, skills and cases have **not** been reviewed by a domain expert and have **no results**. Each case set contains one negative control (a well-documented claim that should not be flagged) so that over-flagging can be measured. Do not rely on a pack for real work until an expert has reviewed it and Experiment 01's design has been run on it.

The legal pack never gives legal advice. A citation without a supplied source is marked **UNVERIFIED**, never "false": the framework cannot know. Language models invent citations, so every citation is treated as a candidate for checking against an official database.

## Adding a pack

1. Create `tropic_ai/domain_packs/<name>/profile.json` (copy a sibling). Required keys: `name`, `title`, `maturity`, `chain_fields`, `skills`. Optional: `required_fields`, `relations`, `rules`, `reviewers_needed`.
2. Rules are conjunctive conditions under `when`: `claim_regex`, `relation_in`, `status_in`, `min_status`, `field_empty` (all listed fields empty), `field_present`. Domain-specific chain fields live in `ClaimRecord.extra`.
3. Add `SKILL.md` and `evals/evals.json` (each case: `id`, `prompt`, `assertions`, `expected_*`). Include at least one negative control.
4. Set `maturity` to `experimental` until an expert reviews it. Only `evaluated-limited` or higher after a result exists.
5. Add tests in `tests/`.

## Quarantine and shadow mode

- **Quarantine:** a claim is held if its chain is incomplete for its domain, if any rule or the scale/period check targets it, if its status is weak, or if no person has validated its latest version. `gate()` raises for irreversible actions unless a person validated it and no finding is open.
- **Shadow mode:** `python -m tropic_ai check ledger.jsonl --domain legal --shadow` records what would have been flagged and blocks nothing. Run it first; enforce only after you see its false-positive rate.

## What the signature does and does not give

An Ed25519 signature shows an entry came from the holder of a key and was not altered. It is **not a trusted timestamp**. Publish `python -m tropic_ai ledger ledger.jsonl` (the head hash) in something dated, such as a tagged release or the Zenodo record, to anchor the ledger in time. Keys never go in the repository (`*.key` is git-ignored).

## Languages and cost

Verb lists and rules cover Portuguese, English, Spanish, French and Indonesian (starting lists; extend them). Mechanical checks need no model and no network, and also run in the browser (`docs/web/index.html`). For model-based audits, any OpenAI-compatible server works (`--provider openai-compatible`), including free local models. The skills' effect has been measured on one model only.

## Added in 0.5.0

| Pack | Status | Focus | Cases |
|---|---|---|---|
| `bioinformatics-oncology` (extends `bioinformatics`) | **experimental** | tumour cohorts, survival cut-points, drivers, biomarker validation ladder, cell-line authentication | 4 |
| `bioinformatics-neurodegeneration` (extends `bioinformatics`) | **experimental** | post-mortem and bulk brain composition, reverse causation in fluid biomarkers, animal-to-human gap | 4 |
| `bioinformatics-tropical-disease` (extends `bioinformatics`) | **experimental** | genotype vs phenotype in resistance, mixed infection, sampling frame in phylogeography, governance | 4 |
| `legal` sub-skill `legal-decision-audit` | **experimental** | decision vs norms in force, sumulas, qualified precedents, hierarchy; jurisdiction profiles | 6 |
| `tropical` sub-skill `ses-source-integration` | evaluated-limited pack, new sub-skill unevaluated | diverse sources, community perception, social representations, participation | 6 |

Theory behind these choices: `FUNDAMENTOS_TEORICOS.md`.

## Added in 0.6.0

| Pack | Status | Focus | Cases |
|---|---|---|---|
| `statistics-design` | **experimental** | replication unit, multiplicity, effect size, absence of evidence | 5 |
| `economics-policy` | **experimental** | counterfactual, discounting, additionality, distribution, scenarios | 5 |
| `ethics-data-sovereignty` | **experimental** | consent, access permits, CARE, sensitive locations, benefit sharing, return of results | 5 |

## Added in 0.7.0

| Pack | Status | Focus | Cases |
|---|---|---|---|
| `inquiry-refutation` | **experimental** | consequences, refuting observations, falsification attempts, rival explanations | 5 |
