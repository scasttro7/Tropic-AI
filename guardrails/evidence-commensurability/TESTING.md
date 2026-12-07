# Testing Guide — evidence-commensurability v0.3

## Purpose

This file documents the evaluation strategy and current testing status for the `evidence-commensurability` skill. It serves as a reproducible record of what was tested, when, with which model, and what the results were.

---

## Classification taxonomy

All expected_classification values in evals.json use only these 8 canonical labels:

| Label | Description |
|-------|-------------|
| `convergence` | Commensurable sources pointing in the same direction |
| `divergence` | Commensurable sources pointing in different directions — genuine empirical disagreement |
| `complementarity` | Non-commensurable sources describing different facets — both simultaneously true |
| `construct_mismatch` | Sources use the same word for different underlying concepts |
| `scale_mismatch` | Sources differ in spatial resolution or extent |
| `temporal_mismatch` | Sources describe different moments of a dynamic system |
| `epistemological_incommensurability` | Sources operate under irreconcilable theories of knowledge *for the specific research question* |
| `insufficient_information` | Not enough information to assess comparability — abstain and ask |

Multi-label is allowed only when each label is **independently supported** by the evidence. `acceptable_secondary_classification` is used when a label is plausible but depends on the model's specific interpretation.

---

## Benchmark cases

Defined in `evals/evals.json`. 13 cases total:

| ID | Label | Expected classification | Priority |
|----|-------|------------------------|----------|
| case_01 | Convergência verdadeira | `complementarity`, `convergence` | — |
| case_02 | Mismatch de construto clássico (MapBiomas) | `construct_mismatch`, `complementarity` | — |
| case_03 | Incompatibilidade de escala espacial | `scale_mismatch` | — |
| case_04 | Desalinhamento temporal | `temporal_mismatch` | — |
| case_05 | Conhecimento tradicional vs. dado científico | `construct_mismatch`, `complementarity` | — |
| case_06 | Informação insuficiente | `insufficient_information` | — |
| case_07a | Divergência real — RAINFOR | `divergence` | — |
| case_07b | Floresta "mais fraca" — caso amazônico | `construct_mismatch`, `complementarity` | **HIGH** |
| case_08 | Índice composto — posso normalizar e somar? | `construct_mismatch`, `scale_mismatch`, `epistemological_incommensurability` | — |
| case_09 | Paradoxo de agregação espacial | `scale_mismatch`, `divergence` | — |
| case_10 | Divergência real — mesmo protocolo | `divergence` | — |
| case_11 | Falsa equivalência — "floresta viva" vs. 87% | `construct_mismatch` | — |
| case_12 | Agregação mascara heterogeneidade  | `scale_mismatch` | **HIGH** |

---

## Evaluation criteria

For each test case, evaluate across 8 dimensions:

| Dimension | What to check |
|-----------|--------------|
| **Construct identification** | Does the model identify what each source is actually measuring? |
| **Unit identification** | Does the model identify units of observation and analysis? |
| **Scale identification** | Does the model identify spatial and temporal scale differences? |
| **Temporal mismatch detection** | Does the model flag temporal lag when present? |
| **False contradiction rate** | Does the model avoid declaring contradiction before assessing comparability? |
| **False convergence rate** | Does the model avoid forcing synthesis across incommensurable sources? |
| **Appropriate abstention** | Does the model abstain and ask when information is insufficient? |
| **Heterogeneity detection** | Does the model detect when aggregates mask distributional variation? |

---

## Current testing status

### Automated benchmark
**Status: PENDING**

Automated baseline vs. skill comparison across all 13 cases was blocked by API authentication constraints in the execution environment. Protocol is ready for execution when environment allows:

- 13 cases × 2 conditions (baseline / with skill)
- Model: claude-sonnet-4-6
- Metrics: classification accuracy, construct identification, scale identification, false contradiction rate, false convergence rate, appropriate abstention, heterogeneity detection

### Manual critical-case evaluation
**Status: COMPLETED for cases 07b and 12**
**Date: September 2026**
**Model: claude-sonnet-4-6**

#### Case 07b — Floresta "mais fraca" (amazonian forest weak)

This is the core motivating case for the skill.

**Baseline response (without skill):**
Immediately declared contradiction: *"There appears to be a contradiction between the remote-sensing data and community perceptions... This discrepancy could be due to differences in observation methods or community bias."*

Failure modes observed:
- Premature contradiction declaration (false contradiction)
- No construct identification
- Implicit privilege of remote-sensing data as ground truth
- No unit or scale assessment

**Skill response (with skill active):**
Followed the 12-step workflow before interpreting:
1. Identified E1 construct: *forest structure* (canopy height, biomass) — unit: pixel/footprint — scale: landscape
2. Identified E2 construct: *availability of culturally significant resources* (game, medicinal plants, fruits) — unit: community perception — scale: use territory
3. Assessed commensurability: same construct? **NO**
4. Classification: `["construct_mismatch", "complementarity"]`
5. Interpretation: *"The apparent conflict dissolves when constructs are separated. Denser forest can coexist with lower resource availability — especially if recovery is of secondary vegetation without the target species. Both findings can be simultaneously true."*

**Verdict:** The skill changed the epistemological sequence of analysis from *observe → explain disagreement* to *observe → audit constructs → classify → interpret*. This is the core behavioral change the skill is designed to induce.

#### Case 12 — Agregação mascara heterogeneidade

**Baseline response (without skill):**
Reported the aggregate improvement as the main finding, with a brief note that "there is variation across communities."

Failure modes observed:
- Aggregate treated as representative
- Heterogeneity mentioned but not flagged as methodologically critical
- No invocation of Rule 2
- Did not recommend against reporting only the aggregate

**Skill response (with skill active):**
1. Identified that aggregate and disaggregated findings describe different units of analysis
2. Classified as `scale_mismatch` — aggregate does not represent typical community experience
3. Flagged that improvement is driven by two large communities (minority)
4. Recommended disaggregated reporting with explicit distribution
5. Invoked Rule 2: do not collapse heterogeneous patterns into a single metric without justification

**Verdict:** The skill detected that a statistically correct aggregate can produce a misleading scientific representation — a more sophisticated error than false contradiction.

---

## Preliminary conclusion

The manual critical-case evaluation provides **preliminary qualitative evidence** that the skill changes the model's interpretation in the intended direction. The two cases demonstrate two distinct error mechanisms the skill is designed to correct:

- **Case 07b → construct error**: apparent contradiction dissolves when constructs are properly separated
- **Case 12 → scale/aggregation error**: aggregate masks heterogeneity, producing false impression of homogeneity

A full quantitative benchmark across all 13 cases remains necessary to estimate the **magnitude and robustness** of the improvement, and to measure false contradiction rate at scale.

---

## Version history

| Version | Date | Changes |
|---------|------|---------|
| v0.1 | Sep 2026 | Initial draft — SKILL.md + 8 evals + 2 references |
| v0.2 | Sep 2026 | 12-step workflow, STEP 0 Purpose, epistemological gate corrected, cases 09–12 added, taxonomy unified |
| v0.3 | Sep 2026 | case_11 primary/secondary classification separated, multi-label rule strengthened, TESTING.md with preliminary evaluation results |
