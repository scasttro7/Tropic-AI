# Evaluation summary (preliminary)

**Version:** guardrail skills v0.2 · **Date:** September 2026 · **Type:** manual, qualitative and rubric-based

This summary reports what has been done and, as importantly, what has not.

## cross-discipline-bridge: ablation

Three conditions: **A** no extra instruction; **B** one constitutional rule only ("identify the structural problem the method solves and confirm it exists in the target context; do not transfer on surface similarity"); **C** the full skill. Rubric: four dimensions, 0 to 1 each (structural abstraction, justified transferability, Transfer Map, explicit caveats).

| Version of the ablation | A | B | C | False bridges (A → B, C) |
|---|---|---|---|---|
| 5 synthetic cases (incl. one negative control) | 0/21 | 11/21 | 18/21 | 1/5 → 0/5 |
| 6 cases (the 5 above + 1 case drawn from a real thesis problem) | 0/25 | 13/25 | 22/25 | 1/6 → 0/6 |

Reading: the single rule already triggers structural comparison; the full architecture adds the structured Transfer Map and explicit caveats. Both guarded conditions rejected the negative control (a purely verbal analogy).

## evidence-commensurability

Two priority cases were assessed qualitatively. The skill changes the order of analysis: it audits what each source measures before interpreting an apparent disagreement, and treats traditional and Indigenous knowledge as a first-class evidence system.

## cross-section-consistency: origin

The sixth skill came from an unplanned field test. An article drafted with the first five skills classified a claim as supported by analogy but later described it with a verb implying historical identity. No single skill compares two sections of the same document, so none caught it.

## Joint sequential test

A sequential test of two skills on one scenario suggested that the first skill's output can narrow the solution space available to the second. A scenario-design error was found after execution and is documented in the full report. Treat this as a hypothesis, not a result.

## Benchmark size

65 cases written across the six skills, with adversarial and paraphrase variants and an external-testing protocol. Only the cases above have been run.

## Limitations

- All scoring was done by the system that designed the skills: one evaluator, single runs, no replication.
- Baseline scores of 0 may inflate the contrast.
- Four of the six skills have not been evaluated.
- No automated scoring and no cases outside socioecological and biomedical research yet.
- Wording of the constitutional rule in condition B was not varied.

## What is needed next

Independent evaluators; replication across prompt variants and repeated runs; automated scoring; cross-domain cases. The full preliminary report is available on request.
