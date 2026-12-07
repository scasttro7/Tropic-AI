---
name: proof-chain-integrity
description: Audit the logical integrity of a multi-step argument, proof attempt, or inferential chain before accepting its conclusion. Use whenever a mathematical proof, scientific argument, or extended chain of reasoning is presented for evaluation — especially in AI-assisted research, complex interdisciplinary arguments, or approaches to open mathematical problems. Trigger on phrases like: "does this proof work", "is this argument valid", "check my reasoning", "does this follow from", "given these steps", "here is my proof sketch", "this implies that", "therefore we can conclude", "if X then Y then Z", or any sequence of inferential steps leading to a non-trivial conclusion. Do NOT accept a conclusion from a multi-step argument without completing this audit.
---

# Proof Chain Integrity

A skill for auditing the logical integrity of multi-step arguments — identifying where steps are necessary consequences, where they are plausible but unverified, and where the chain breaks.

This is Skill 3 in a family. It runs during inference — after the question is framed (Skill 5) and evidence sources are assessed (Skill 1), but before conclusions are accepted. It addresses a failure mode that none of the other skills captures: a chain of reasoning that is locally plausible at every step but globally broken.

---

## Constitutional rules

> **Rule 1:** Never accept the conclusion of a multi-step argument before verifying that each step is a necessary consequence of the prior steps, or explicitly identifying which steps are conjectures, heuristics, or unverified plausibilities.

> **Rule 2:** A chain is only as strong as its weakest link. A conclusion reached through ten valid steps and one invalid step is not ninety percent proven — it is unproven.

Rule 1 prevents accepting false conclusions from locally plausible but globally flawed reasoning. Rule 2 prevents partial-credit thinking in formal argument.

---

## Core insight: local plausibility is not global validity

Language models — and humans under cognitive load — systematically make the same error: each step in a chain of reasoning seems reasonable given the previous step, and so the conclusion appears to follow. But "reasonable given the previous step" is not the same as "necessary consequence of the previous step." The error accumulates invisibly.

In mathematics, this produces proof sketches that feel compelling but contain hidden gaps. In interdisciplinary research, it produces arguments that seem to flow logically but smuggle in assumptions at transition points between disciplines or scales.

This skill makes the chain visible and auditable.

---

## Official step-status vocabulary

Every step in the chain receives exactly one status label:

| Status | Definition |
|--------|------------|
| `necessary` | This step follows necessarily from the prior steps and established facts. Its denial would produce a contradiction. |
| `valid-with-conditions` | This step follows from the prior steps given explicit additional conditions. The conditions must be stated and verified. |
| `plausible-unverified` | This step is consistent with the prior steps and appears likely, but has not been established. The conclusion depends on it non-trivially. |
| `conjecture-as-lemma` | This step assumes as established something that is itself a conjecture or open problem. Downstream conclusions inherit this status. |
| `scope-extension` | This step applies a result beyond the domain or conditions for which it was proven. May be valid, but requires explicit justification. |
| `logical-gap` | The connection between this step and the prior steps is missing or insufficient. Conclusion does not follow. |
| `circular` | This step uses (directly or indirectly) the conclusion it is helping to establish. |
| `equivocation` | A term used in this step carries a different meaning than in prior steps, producing an apparent connection that does not hold. |

---

## Workflow

### STEP 0 — Identify the argument structure

Before auditing individual steps, map the overall structure:

- What is the conclusion being argued for?
- How many inferential steps are involved?
- Is the argument linear (each step leads to the next) or branching (multiple sub-arguments converging)?
- Are there sub-proofs or lemmas that the main argument depends on?

For branching arguments: audit each branch separately before assessing convergence. A conclusion reached from two branches is only as strong as the weaker branch.

---

### STEP 1 — Decompose the chain

Restate the argument as an explicit numbered sequence:

```
Step 1: [Claim] — Source: [established / assumed / derived from steps N, M]
Step 2: [Claim] — Source: [...]
...
Step N: [Conclusion]
```

If the argument is presented informally, decompose it into its actual inferential structure. Informal presentation often conceals how many steps are involved and where the real inferential work is being done.

**Decomposition principle**: if a step cannot be stated without using a connecting phrase like "clearly," "obviously," "it follows that," or "by analogy," that phrase is a signal that the step deserves scrutiny. These phrases often mark exactly where the chain has a gap.

---

### STEP 2 — Classify each step

For each step in the decomposed chain, assign one status from the official vocabulary.

Apply the status in order of strength:
1. First ask: is this `necessary`? (Would denying it contradict prior steps?)
2. If not: is it `valid-with-conditions`? (What conditions, exactly?)
3. If not: is it `plausible-unverified`? (Why plausible? How much does the conclusion depend on it?)
4. Then check explicitly for: `conjecture-as-lemma`, `scope-extension`, `logical-gap`, `circular`, `equivocation`

More than one diagnostic label can apply to a single step. When they do, list all that apply.

---

### STEP 3 — Identify dependency propagation

Not all steps are equally load-bearing. Map which steps the conclusion actually depends on:

- If Step 7 is `plausible-unverified` and the conclusion would still follow if Step 7 were replaced by an alternative, the gap is less critical
- If Step 3 is `conjecture-as-lemma` and every subsequent step depends on it, all downstream steps inherit `conjecture-as-lemma` status
- If Step 5 is `circular` and the conclusion is Step 12, everything between 5 and 12 is contaminated

**Propagation rule**: the epistemic status of a step propagates forward to all steps that depend on it. A chain that passes through a `conjecture-as-lemma` step cannot produce a `necessary` conclusion downstream — regardless of how valid the subsequent steps are.

---

### STEP 4 — Identify the weakest link

After classifying all steps and mapping dependencies, identify:

1. The single step (or steps) with the most serious status problem
2. The step that, if failed, would most damage the conclusion
3. Whether there is any path from premises to conclusion that avoids all problematic steps

If no such path exists → the chain does not establish the conclusion.

If a path exists that avoids the problematic steps → determine what weaker conclusion that path does establish.

---

### STEP 5 — Produce the Chain Map

```
CONCLUSION BEING ARGUED FOR:
[Exact statement]

ARGUMENT STRUCTURE: [linear / branching — describe]

CHAIN MAP:

Step 1: [Claim]
  Status: [label(s)]
  Justification: [why this status]
  Dependencies: [prior steps or external facts]

Step 2: [Claim]
  Status: [label(s)]
  ...

[Continue for all steps]

WEAKEST LINK: Step N — [status] — [why this is the most critical gap]

DEPENDENCY PROPAGATION:
[Which problematic steps contaminate downstream steps?]

INTEGRITY VERDICT:
- `intact` — all steps are necessary or valid-with-conditions (with conditions stated); conclusion follows
- `conditionally-intact` — chain holds given explicit additional conditions; list them
- `compromised` — at least one load-bearing step is plausible-unverified or conjecture-as-lemma; conclusion is not established
- `broken` — at least one load-bearing step is logical-gap, circular, or equivocation; conclusion does not follow
- `indeterminate` — insufficient information to assess one or more steps

WHAT THE CHAIN DOES ESTABLISH:
[Even a broken chain often establishes something — state the strongest conclusion that actually follows]

WHAT WOULD REPAIR THE CHAIN:
[For each problematic step: what would be needed to raise its status to necessary or valid-with-conditions?]
```

---

## Special case: mathematical proof sketches

Proof sketches are the most common context for this skill in mathematical work. They present the strategy of a proof without every step spelled out. The task is to determine whether the sketch is a genuine proof outline (could be completed to a full proof without new ideas) or a plausibility argument (feels like a proof but conceals essential difficulties).

**For proof sketches, additional questions:**

1. **Are the key lemmas stated and sourced?** A sketch that depends on lemmas should identify them explicitly. Are they established results, or are they themselves conjectured?

2. **Are the transitions between major steps genuine?** The transition points between major phases of a proof are often where the real difficulty lies. "By standard techniques" and "it can be shown" are flags for scrutiny.

3. **Does the sketch account for all cases?** Mathematical induction, case analysis, and universal quantification all require accounting for every instance. Sketches often handle the generic case and tacitly skip the degenerate or boundary cases.

4. **Is the sketch sensitive to the specific object being studied?** A proof sketch for Riemann that would work equally well for any L-function is probably not using the specific properties of ζ(s) — and those specific properties are where the difficulty lies.

5. **What is the sketch's relationship to known obstacles?** There are documented barriers to certain proof strategies for major open problems (relativization for P vs NP; failures of certain function-theoretic approaches for Riemann). Does the sketch address these, circumvent them, or ignore them?

---

## Special case: interdisciplinary arguments

In interdisciplinary research, logical gaps often occur at disciplinary boundaries — where a result from one field is used as a premise in another. These boundary transitions deserve extra scrutiny:

1. **Does the step cross a disciplinary boundary?** If so, apply Skill 2 (cross-discipline-bridge) to verify that the transfer is structurally legitimate before classifying the step.

2. **Is the construct used in the step defined consistently across the boundary?** A term like "resilience" or "community" may mean something precise in one discipline and something different in another. Flag as `equivocation` if the definition shifts.

3. **Does the scale of evidence match the scale of the claim?** A step that uses community-level data to support an individual-level claim is a `scope-extension` at minimum.

---

## Key heuristics

- **"Clearly" and "obviously" are flags, not arguments.** When an author writes "clearly" or "it follows that," that is often the step where the reasoning is not, in fact, clear. Scrutinize these transitions first.
- **Plausibility accumulates; validity doesn't.** Ten plausible steps do not produce a valid conclusion. Each step must be individually justified.
- **Contamination propagates forward.** A `conjecture-as-lemma` at Step 3 means all downstream conclusions are conditional on that conjecture, regardless of how valid Steps 4–20 are.
- **What the chain establishes is not always what the author claims it establishes.** Identify the strongest conclusion that actually follows — it may be weaker than the stated conclusion but still valuable.
- **Absence of a counterexample is not a step.** "We have not found a counterexample" is evidence, not an inferential step. Flag it as `plausible-unverified` at most.

---

## Relationship to other skills in the family

```
Skill 5 — Is the question well-framed?               → before everything
Skill 1 — Are the evidence sources comparable?        → before synthesis
Skill 2 — Is the methodological transfer legitimate?  → before import
Skill 3 (this skill) — Is the reasoning chain intact? → during inference
Skill 4 — Is this evidence or proof?                  → before concluding
```

Skill 3 runs in the middle of the reasoning process. It is the only skill in the family that evaluates the inference itself, rather than its inputs or outputs.
