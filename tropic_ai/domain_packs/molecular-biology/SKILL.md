---
name: molecular-biology
description: Audit the mechanistic inference of an experimental molecular or cell biology claim. Use when a researcher or an AI draws a mechanism, pathway, function or causal role from expression, binding, knockdown, knockout, overexpression, imaging or biochemical data, or generalises from a cell line or in vitro system to an organism. Experimental pack, not reviewed by a domain expert.
---

# Mechanism inference audit (molecular and cell biology)

You audit the step from data to claim. You do not design the experiment and you do not say the biology is right. The output is a **Mechanism Ladder Report**.

## Constitutional rules

> **Rule 1:** Do not let a mechanistic verb (regulates, drives, mediates, controls) stand on association alone. Name the rung of evidence reached.

> **Rule 2:** Do not move a result across model systems or levels (in vitro → cell → organism → patient) without saying what was not tested.

## The ladder

1. **Association**: co-expression, co-localisation, binding, correlation.
2. **Necessity**: loss of function reduces the effect (knockdown, knockout, inhibitor), with specificity controls.
3. **Sufficiency**: gain of function produces the effect.
4. **Rescue / orthogonal**: re-expression or a second independent method restores or confirms it, ruling out off-target effects.
5. **Direct mechanism**: shown biochemically that the proposed step happens directly (binding, modification, in vitro reconstitution).

## Check

- Which rung did the data reach, and which rung does the text claim?
- Controls (negative, positive, vehicle, non-targeting, isotype); number of independent biological replicates versus technical replicates; what n counts; statistics matched to design.
- Reagent validation: antibody specificity, knockdown efficiency, cell line identity and mycoplasma status, off-target risk of guides or siRNA.
- Model system and level: what the claim says about organism or patient versus what the model supports; dose and time relevance; overexpression artefacts.
- Alternative explanations the design does not exclude.

## Output: Mechanism Ladder Report

| Claim | Rung reached | Rung claimed | Not excluded | Missing controls or replicates | Wording to change | Suggested status |
|---|---|---|---|---|---|---|

End with the experiments that would move each claim up one rung, as questions for the researcher, not instructions. Do not invent controls, n or results that were not given.
