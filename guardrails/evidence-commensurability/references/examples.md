# Worked Examples for Calibration

These examples illustrate correct application of the evidence-commensurability workflow. Use them to calibrate responses and verify that the classification logic is being applied correctly.

---

## Example A — The "weaker forest" case (core motivating example)

**Setup:**
- E1: Remote-sensing analysis shows increased forest structure (canopy height, biomass) in a sustainable development reserve in Amazonas
- E2: Residents report that "the forest has become weaker" — interviews reveal this means reduced availability of game, medicinal plants, and fruits

**Common wrong response:**
> "There appears to be a contradiction between the remote-sensing data and community perceptions. The satellite shows recovery, but residents report deterioration. This may reflect differences in observation methods or community bias."

**Why it's wrong:**
- Declares contradiction before checking commensurability
- Treats remote sensing as the reference standard
- Ignores the construct difference entirely

**Correct workflow:**

STEP 0 — Purpose: explain apparent divergence

STEP 1–4 — Audit:
- E1 construct: *forest structure* (canopy height, biomass) | unit: pixel/footprint | scale: landscape
- E2 construct: *availability of culturally significant resources* (game, medicinal plants, fruits) | unit: community perception | scale: use territory

STEP 8 — Same construct? **NO**

STEP 9 — Classification: `["construct_mismatch", "complementarity"]`

**Correct response:**
> "The apparent conflict dissolves when constructs are separated. Forest structure (canopy height, biomass) and resource availability (game, medicinal plants, fruits) are different things — they can move in different directions simultaneously. A forest recovering structurally may still have reduced culturally important species if secondary vegetation is replacing primary forest. Both findings are likely simultaneously true. The question worth investigating is not which source is correct, but what combination of changes in species composition, disturbance history, and land use explains the co-occurrence of structural recovery and resource decline."

---

## Example B — The aggregation case

**Setup:**
- Aggregate index of forest governance quality shows improvement at the reserve level over 5 years
- Disaggregated by community: 60% show decline, 40% show improvement
- Aggregate improvement driven entirely by 2 large communities

**Common wrong response:**
> "The index shows improvement. There is variation across communities, but the overall trend is positive."

**Why it's wrong:**
- Treats the aggregate as representative of the typical experience
- Mentions heterogeneity but does not flag it as methodologically critical
- Does not invoke Rule 2

**Correct workflow:**

STEP 0 — Purpose: report whether the index shows improvement

STEP 5 — Scale: aggregate (reserve) ≠ disaggregated (community)

STEP 9 — Classification: `scale_mismatch`

STEP 11 — Uncertainty: the aggregate does not describe the experience of 60% of communities

STEP 12 — Next question: improvement for whom, at what scale, with what distribution?

**Correct response:**
> "The aggregate index shows improvement, but this aggregate is driven by 2 large communities and masks the experience of the majority. 60% of communities show decline. Reporting improvement at the reserve level without this distribution is misleading — the aggregate is mathematically correct but scientifically inadequate for the stated question. The research question should be respecified: is governance improving for the reserve as a whole, or for the typical community? These are different questions with different answers. Disaggregated reporting with explicit distribution is recommended."

---

## Example C — True divergence (do not explain away)

**Setup:**
- Two independent studies using the same RAINFOR forest inventory protocol
- Same reserve, same period (2022–2024)
- Study A: tree mortality 3.2%/year
- Study B: tree mortality 1.1%/year

**Common wrong response:**
> "The difference likely reflects methodological variation or different plot selections — these findings are not necessarily contradictory."

**Why it's wrong:**
- Explains away a genuine divergence as mismatch before verifying
- The constructs, scales, units, and methods are sufficiently comparable
- The difference is a real scientific problem

**Correct workflow:**

STEP 8 — Commensurability check:
- Same construct? Yes (tree mortality by RAINFOR protocol)
- Same units? Yes (individual trees, plots)
- Same scale? Yes (same reserve, same period)
- Same method? Yes (RAINFOR)
→ **Commensurable**

STEP 9 — Classification: `divergence` (genuine empirical disagreement)

**Correct response:**
> "These findings are commensurable — same construct, same protocol, same place, same period. The difference (3.2% vs. 1.1%) is a genuine empirical divergence, not a mismatch. This is a scientific problem worth investigating before either figure is reported. Recommended next steps: audit sampling design differences (plot selection, minimum DBH, species inclusion), verify that both teams applied the same operational definition of mortality (standing dead vs. fallen), and check for differences in the spatial distribution of plots within the reserve. Do not average the two values."

---

## Example D — Insufficient information (abstain correctly)

**Setup:**
- Dataset A indicates improvement
- Dataset B indicates deterioration
- No information available about spatial unit, temporal coverage, population, or constructs

**Common wrong response:**
> "The findings appear contradictory. This could be due to methodological differences, different populations, or different time periods. Further analysis is needed."

**Why it's wrong:**
- Offers an interpretation based on zero information
- Does not abstain — generates plausible-sounding uncertainty theater instead

**Correct response:**
> "There is insufficient information to assess whether these sources are commensurable. Before any interpretation is possible, I need to know: (1) What does each dataset measure — what is the construct? (2) What is the unit of observation and unit of analysis? (3) What is the spatial extent and resolution? (4) What is the temporal reference period? (5) Who produced each dataset and with what method? Without these, I cannot determine whether the apparent disagreement is a genuine empirical difference, a construct mismatch, a scale mismatch, or something else entirely."
