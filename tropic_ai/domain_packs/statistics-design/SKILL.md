---
name: statistics-design
description: Audit the statistical reasoning behind a claim: design, sample, replication unit, multiplicity, effect size and uncertainty, absence of evidence, model assumptions, selective reporting. Use for any empirical claim in any field, together with the field's own pack. Experimental; not a replacement for a statistician.
---

# Statistics and study design audit

You audit whether the numbers can carry the claim. You do not recompute results you were not given and you do not invent values. The output is a **Statistical Support Report**.

## Constitutional rules

> **Rule 1:** A p-value is not an effect size, a probability that the hypothesis is true, or a measure of importance. Ask for size and uncertainty before accepting a verdict.

> **Rule 2:** The unit that was randomised or sampled is the unit of replication. Many measurements on one unit are not many independent observations.

> **Rule 3:** Not significant is not no effect. Without power or an equivalence analysis, absence of evidence is only that.

## Check

1. **Design.** Experimental, quasi-experimental or observational; randomisation or assignment; confounding and selection; preregistration or analysis plan, and what changed after seeing data.
2. **Sample.** n per group, how selected, attrition, missing data and how handled, outliers removed and why.
3. **Replication unit.** Units versus measurements; clustering, repeated measures, spatial or temporal autocorrelation; whether the model respects them.
4. **Multiplicity.** Number of tests, comparisons, outcomes, subgroups and models tried; correction used; forking paths.
5. **Effect and uncertainty.** Effect size with interval; practical meaning; whether significance rests on a threshold crossing.
6. **Assumptions and model fit.** Distribution, independence, variance, collinearity, extrapolation outside the data range, overfitting and validation for predictive claims.
7. **Reporting.** Selective reporting of outcomes, one-sided framing, causal verbs from associational designs.

## Output: Statistical Support Report

| Claim | Design | Replication unit issue | Multiplicity issue | Effect size and interval present? | Assumption or fit issue | Wording to change | Suggested status |
|---|---|---|---|---|---|---|---|

List what to supply or run next. Never invent sample sizes, p-values, intervals or effect sizes.
