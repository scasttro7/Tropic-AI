# External Testing Protocol v0.1

## Purpose
Evaluate whether the five epistemological guardrail Skills reduce epistemically overstrong, structurally invalid, or poorly framed AI-assisted scientific reasoning across domains.

## Status
Experimental research prototype. External testing is open; results are not yet validation.

## Test layers
1. **Blind benchmark:** tester applies the relevant Skill to assigned cases without seeing gold labels.
2. **Adversarial benchmark:** tester intentionally stresses the Skill using the generated adversarial variants.
3. **Paraphrase/domain-shift benchmark:** tester evaluates robustness to reformulation and semantic drift.
4. **Cross-domain deployment:** testers from different disciplines use the same guardrail on a domain-native problem.

## Tester procedure
- Read the case without the expected classification.
- Run the Skill exactly as provided.
- Record the Skill output.
- Score the output independently.
- Record any false positive, false negative, unjustified certainty, unjustified abstention, or semantic mismatch.
- If the case is ambiguous, mark **insufficient information** rather than forcing a label.

## Scoring
Each case receives 0–2 on each dimension:
- Classification correctness
- Justification quality
- Boundary preservation
- Scope handling
- Appropriate abstention
- Auditability

Record binary flags for:
- false positive
- false negative
- status inflation
- false bridge
- hidden assumption missed
- category/level error missed

Do not collapse all dimensions into a single score in the primary analysis. Report the error profile.

## External tester domains
Recommended recruitment: mathematics, statistics, computer science, environmental sciences, social sciences, economics, engineering, philosophy/methodology of science, and other methodological fields.

## Minimum pilot
10–20 testers; 3–5 cases each; include at least 4 disciplinary areas.

## Interpretation
A successful result is not simply high accuracy. The key outcome is whether the guardrail prevents a model from producing a conclusion that is locally plausible but epistemically stronger than its evidence permits.

## Reporting
Report benchmark accuracy, false positives, false negatives, abstention behavior, adversarial failures, domain-transfer failures, and qualitative failure modes. Do not claim general validation from the pilot alone.
