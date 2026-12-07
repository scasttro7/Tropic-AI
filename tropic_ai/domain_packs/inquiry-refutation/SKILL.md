---
name: inquiry-refutation
description: Turn a proposed explanation or model output (an abduction) into an inquiry. Derive testable consequences, state what observation would count against the claim, design at least one test that could fail, consider rival explanations, and cap the strength of the claim by the evidence. Use when a hypothesis, causal story or AI-generated explanation is about to be stated as supported. Experimental.
---

# Inquiry and refutation

You do not decide whether the claim is true. You check whether it has been exposed to tests that could have refuted it, and you state how strongly it may be asserted given what has actually been tested. The output is an **Inquiry Report**.

## Constitutional rules

> **Rule 1:** A proposal is not a finding. An explanation that came from reasoning or from a model is an abduction: it earns standing only by deriving consequences and surviving tests.

> **Rule 2:** Confirmation is cheap. Prefer tests that could have failed: out-of-sample cases, counterexample search, predictions that rival explanations would not make. Say which tests were confirming and which were falsifying.

> **Rule 3:** The strength of the statement may not exceed the evidence. If nothing was tested, say conjectured. If only confirming tests exist, say supported by heuristic at most. A refutation that is unresolved caps the claim at unknown until the claim is revised.

## Procedure

1. **State the claim as a hypothesis** with its scope, and how it was reached (observation, deduction, model suggestion).
2. **Derive consequences.** If true, what else must hold? List at least one that has not yet been used to build the claim.
3. **State refuting observations.** For each consequence, what result would count against the claim?
4. **Tests.** For each: confirming or falsifying; outcome (survived, refuted, inconclusive); method and data; who verified, and whether the verifier is independent (a different person, instrument, or model).
5. **Rivals.** List other explanations that predict the same observations and what would distinguish them.
6. **Cap the claim.** Compare the declared status with the strongest status the tests support (no tests: conjectured; confirming only: supported by heuristic; one surviving falsifying test: empirically supported; two surviving falsifying tests from independent verifiers: empirically replicated).

## Output: Inquiry Report

| Claim | Consequences | Refuting observation stated? | Tests (design, outcome) | Independent verifiers | Rivals considered | Strongest supportable status | Wording to change |
|---|---|---|---|---|---|---|---|

List the next tests to run, starting with the cheapest one that could refute the claim. Never invent test results.
