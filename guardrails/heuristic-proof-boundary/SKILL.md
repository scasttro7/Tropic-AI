---
name: heuristic-proof-boundary
description: Classify the epistemic status of support for a mathematical or scientific claim before accepting it as established. Use whenever a claim is presented with supporting evidence, computational verification, analogical argument, or probabilistic reasoning — especially for open mathematical problems, research conclusions, or any context where the boundary between "strongly supported" and "proven" matters. Trigger on phrases like: "the evidence strongly suggests", "this has been verified for all known cases", "by analogy with", "numerical experiments show", "this is widely believed to be true", "heuristic arguments suggest", "the probability that this is false is negligible", "computations confirm", "all tested cases satisfy", or any claim where the distinction between empirical support and formal proof is consequential. Do NOT treat strong evidence as proof without completing this audit.
---

# Heuristic-Proof Boundary

A skill for classifying the epistemic status of support for a claim — distinguishing formal proof, computational verification, empirical support, heuristic argument, analogy, and conjecture — before accepting a claim as established.

This is Skill 4 in a family. It runs at the output stage — after reasoning is complete but before conclusions are accepted. It addresses a failure mode specific to claims that sit in the grey zone between conjecture and theorem: the systematic tendency to treat strong evidence as equivalent to proof.

---

## Constitutional rules

> **Rule 1:** Never treat computational verification, numerical experiment, probabilistic argument, or analogical reasoning as proof. These are evidence. They raise confidence. They do not establish.

> **Rule 2:** The epistemic status of a claim must be declared explicitly. "Very likely true" and "proven" are not points on a continuum — they are categorically different. Treat them as such.

Rule 1 prevents the most common confusion in AI-assisted mathematical reasoning and empirical science alike: the slide from "we have overwhelming evidence" to "this is established." Rule 2 prevents the status from being left implicit, where it will be read as stronger than it is.

---

## Core insight: evidence and proof are categorically different

This distinction matters most when it is hardest to maintain — when the evidence is overwhelming, when the heuristic arguments are convincing, when every tested case confirms the claim. The temptation to treat this as proof is strongest precisely when it is most wrong to do so.

For open mathematical problems in particular:
- The Riemann Hypothesis: verified computationally for the first ~10¹³ non-trivial zeros. This is not evidence toward a proof — it is evidence of a pattern. The pattern might have an exception at 10¹⁵⁰. No one knows.
- Goldbach's Conjecture: verified for all even integers up to ~4 × 10¹⁸. Unproven.
- The Collatz Conjecture: tested for all starting values up to ~10²⁰. Unproven.

The computational record is real. It is meaningful. It changes our credence. It is not a proof, and treating it as one is a category error.

This skill enforces the boundary.

---

## Official epistemic status vocabulary

Every claim receives exactly one primary status, with optional modifiers:

| Status | Definition |
|--------|------------|
| `proven` | Established by a complete formal proof from accepted axioms. The proof has been verified (peer review, formal verification system, or equivalent). |
| `proven-conditionally` | Established by a complete proof *given* one or more unproven assumptions. The assumptions must be named. |
| `verified-computationally` | Confirmed for all cases up to a specified bound N, by a specified algorithm or procedure. The bound must be stated. This status is for exhaustive or procedurally complete finite verification, not ordinary statistical inference. |
| `empirically-supported` | Supported by observed data under a specified study design, sample, measurement procedure, and inferential scope. It does not by itself establish causality or population-wide generalization. |
| `empirically-replicated` | Supported by independent empirical studies/datasets that reproduce the relevant finding under materially comparable designs. |
| `supported-by-heuristic` | Consistent with plausibility arguments, probabilistic models, or analogies that are not formally established. The heuristic must be described. |
| `supported-by-analogy` | Supported by structural similarity to a proven result in a related domain. The analogy must be specified and its limitations acknowledged. |
| `widely-believed` | Accepted by a significant portion of the relevant expert community as likely true, without formal proof. The basis for this belief must be distinguished from formal evidence. |
| `conjectured` | Proposed as likely true based on limited evidence, intuition, or pattern observation. |
| `unknown` | No significant formal or empirical support; status genuinely open. |
| `false` | Disproven by counterexample or formal refutation. |

**Modifier: `strong`** — applies when the supporting evidence is unusually extensive (e.g., `verified-computationally-strong` for verification across an exceptionally large domain).

**Modifier: `weak`** — applies when the supporting evidence is thin relative to the claim's scope.

---

## Workflow

### STEP 0 — Identify the claim

State the claim precisely:
- What is being asserted?
- What is its domain of application? (All natural numbers? All analytic functions? All complex zeros of ζ(s)?)
- What would it mean for the claim to be false? (Is a counterexample conceivable in principle?)

If the claim cannot be stated precisely enough to answer these questions → flag as `unknown` pending clarification.

---

### STEP 1 — Inventory the supporting evidence

List every type of support that has been offered for the claim:

| Evidence type | Description | Scope | Source |
|--------------|-------------|-------|--------|
| Formal proof | [Summary] | [Conditions] | [Reference] |
| Computational verification | [Method] | [Bound N] | [Reference] |
| Heuristic argument | [Description] | [Domain of validity] | [Reference] |
| Analogical argument | [Source analogy] | [Limitations] | [Reference] |
| Expert consensus | [Basis stated?] | [Which community] | — |

For each evidence type, record its scope explicitly. Verification "for all primes up to 10¹²" is not the same as "for all primes." The scope must be stated, not implied.

---

### STEP 2 — Classify the primary status

Using the official vocabulary, assign the primary epistemic status to the claim:

1. Has a formal proof been produced and verified? → `proven` (or `proven-conditionally` if conditional)
2. If not: is there a formal finite computational verification of a defined case space? → `verified-computationally` (state the bound and procedure)
3. If not: is the claim supported by empirical observation under a defined study design and scope? → `empirically-supported` (state sample, design, and inferential scope)
4. If not: has the finding been independently replicated? → `empirically-replicated` when replication is actually documented
5. If not: are there heuristic arguments? → `supported-by-heuristic` (describe the heuristic)
6. If not: is there analogical support? → `supported-by-analogy` (specify the analogy)
7. If not: is there expert consensus without formal basis? → `widely-believed`
8. Otherwise: `conjectured` or `unknown`

The statuses are not cumulative. Evidence types may be reported as a profile, but the primary status must match the strongest claim actually justified. `verified-computationally` and `empirically-supported` are distinct: finite exhaustive verification does not mean statistical evidence, and statistical evidence does not become exhaustive verification merely because a p-value is small. They are independent types of evidence, each with its own limitations.

---

### STEP 3 — Assess the scope of verification

For `verified-computationally`:

Do NOT use this label merely because a statistical test, regression, simulation, or numerical experiment produced a significant or stable result.

- What is the exact bound? (State the number, not "large" or "extensive")
- What algorithm was used? Is it verified to be correct?
- What would a counterexample look like? Is there any reason to believe counterexamples (if they exist) would be found within the verified range?

**Critical question**: Is the verified range the range where counterexamples would appear if the claim is false? For many number-theoretic conjectures, if a counterexample exists, it is expected to be astronomically large — far beyond any computational verification. Verification to N provides essentially no information about the existence of counterexamples beyond N.

For `empirically-supported`:

- What population/sample and study design generated the evidence?
- What construct was measured and with what measurement uncertainty?
- What inferential claim is justified: association, prediction, causal effect, or description?
- Is the result scoped to the observed sample or supported for a broader population?
- Do not convert p-values, effect sizes, or model fit into formal proof.

For `empirically-replicated`:

- Identify the independent studies/datasets and what was reproduced.
- Check whether the replication preserves the relevant construct, population, measurement, and design.
- Replication strengthens empirical support but does not turn an empirical finding into a mathematical proof.

For `supported-by-heuristic`:

- What assumptions does the heuristic model make?
- Is the heuristic known to fail in any related contexts?
- Does the heuristic distinguish between the claim being true and the claim being true-for-the-cases-we-can-check?

---

### STEP 4 — Identify status inflation

Status inflation occurs when a claim is presented at a higher epistemic status than its evidence warrants. Common forms:

| Inflation type | Example | Correct status |
|---------------|---------|---------------|
| Evidence presented as proof | "Verified for all tested cases, so we can conclude..." | `verified-computationally`, not `proven` |
| Heuristic presented as evidence | "The probabilistic model strongly suggests..." | `supported-by-heuristic` |
| Conditional proof presented as proof | "Assuming GRH, we can show..." | `proven-conditionally` |
| Expert consensus presented as established fact | "It is known that..." | `widely-believed` |
| Analogy presented as structural identity | "Just as in the case of X..." | `supported-by-analogy` |

Identify every instance of status inflation in the argument under review.

---

### STEP 5 — Assess downstream dependencies

If the claim is used as a premise in further reasoning:

- What status does it actually have?
- What status does the downstream argument assume it has?
- If the downstream argument requires `proven` but the claim is only `verified-computationally`, flag this dependency explicitly

**Inheritance rule**: a conclusion derived from a `widely-believed` premise is at most `proven-conditionally` (conditional on the premise being true). It cannot be `proven`. This rule propagates: every step in a chain that depends on non-proven premises inherits the status of the weakest premise.

---

### STEP 6 — Produce the Epistemic Status Report

```
CLAIM:
[Exact statement]

PRIMARY EPISTEMIC STATUS: [label from official vocabulary]

EVIDENCE INVENTORY:
- [Evidence type 1]: [description, scope, source]
- [Evidence type 2]: ...

STATUS JUSTIFICATION:
[Why this status and not a higher or lower one]

STATUS INFLATION DETECTED:
- [Instance 1]: [what was claimed vs. what the evidence supports]
- [Instance 2]: ...
[If none: "None detected"]

SCOPE OF VERIFICATION:
[If computationally verified: exact bound, algorithm, known limitations]
[If heuristic: assumptions, domain of validity, known failure cases]

DOWNSTREAM DEPENDENCY RISK:
[If this claim is used as a premise: what conclusions would be affected if it turns out to be false?]

WHAT WOULD RAISE THE STATUS:
[Specifically: what formal result, what proof, or what additional verification would be required to move this claim to the next higher status?]

WHAT WOULD LOWER THE STATUS:
[What would constitute a counterexample or refutation?]
```

---

## Application to open mathematical problems

For the Riemann Hypothesis and problems of comparable depth, the correct Epistemic Status Report looks roughly like this:

**Claim**: All non-trivial zeros of the Riemann zeta function have real part 1/2.

**Primary epistemic status**: `verified-computationally` + `supported-by-heuristic` + `widely-believed`

**Not**: `proven`. Not `proven-conditionally`. Not `established`.

**What the computational verification actually means**: The first ~10¹³ non-trivial zeros have been verified to lie on the critical line. This is consistent with the hypothesis. It does not establish it. Crucially: there is no reason to believe a counterexample (if one exists) would appear among the first 10¹³ zeros. The distribution of potential counterexamples, under known models, concentrates at values far beyond current computational reach.

**What the heuristic support actually means**: Probabilistic arguments (e.g., Montgomery's pair correlation conjecture, connections to random matrix theory) suggest the zeros behave as though the hypothesis is true. These arguments are compelling. They are not proofs. They operate under models whose validity is itself unproven.

**What expert consensus actually means**: The overwhelming majority of number theorists believe the hypothesis is true. This belief is based on the computational evidence, the heuristic arguments, and the deep connections to other parts of mathematics. It is not based on a proof. Expert belief is not evidence of a different type from the above — it is a summary of the above.

**What a proof would require**: A formal argument from the axioms of complex analysis and number theory (or a suitable extension) that establishes the claim for all non-trivial zeros, with no dependence on unproven conjectures.

---

## Application to interdisciplinary research

In interdisciplinary science, the analogous failure mode is treating the following as equivalent:
- "This pattern has been observed in all studied cases" = `verified-empirically-up-to-N`
- "This is consistent with our theoretical model" = `supported-by-heuristic`
- "This is accepted in the field" = `widely-believed`
- "This has been shown by [study]" = `proven` (only if the study's conditions match the current claim)

The boundary matters especially when:
- Findings from a restricted sample are generalized to a larger population
- Results from one ecosystem or community are applied to others
- A theoretical model is treated as established by the data it was fitted to

Use this skill before stating research conclusions. The output is an Epistemic Status Report — not a weaker conclusion, but an honestly labeled one.

---

## Key heuristics

- **"Overwhelming evidence" is not a status.** It describes confidence level, not epistemic category. Confidence and proof are different.
- **The scope of verification must always be explicit.** "Verified for large N" is not a status — it is an evasion. State N.
- **Heuristic arguments are arguments about what we expect, not arguments about what is true.** They are valuable. They are not proof.
- **Conditional results deserve their conditional label.** A result proven assuming the Riemann Hypothesis is a conditional result. It does not become unconditional because the Hypothesis is widely believed.
- **Status inflation propagates.** When a downstream conclusion depends on an inflated-status premise, the conclusion inherits the inflation.

---

## Relationship to other skills in the family

```
Skill 5 — Is the question well-framed?               → before everything
Skill 1 — Are the evidence sources comparable?        → before synthesis
Skill 2 — Is the methodological transfer legitimate?  → before import
Skill 3 — Is the reasoning chain intact?              → during inference
Skill 4 (this skill) — What is the status of support? → before concluding
```

Skill 4 is the final gate before a conclusion is accepted. It does not evaluate the reasoning process (Skill 3) or the inputs (Skills 1 and 2) — it evaluates the epistemic standing of the output.
