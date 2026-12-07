# Epistemological Guardrail Skills for AI-Native Scientific Reasoning

**Author:** Sabrina Castro da Silva  
**Affiliation:** PPGCASA/UFAM — Graduate Program in Environmental Sciences and Sustainability in the Amazon  
**Date:** September 2026  
**Status:** v0.2 — external testing release candidate (6-Skill family; 65 benchmark cases; Skill 6 added from field test)

---

## What this is

A family of six Claude skills designed as epistemological guardrails for AI-assisted scientific reasoning. Each skill imposes a legitimacy gate at a distinct stage of the reasoning process — preventing six distinct classes of error that language models systematically produce.

No skill produces a synthesis. All six produce structured assessments the researcher uses to make a methodological decision.

---

## The family

| Skill | Version | Stage | Gate | Protects against |
|-------|---------|-------|------|-----------------|
| `question-frame-audit` | v0.1 | Before everything | Frame adequacy | Rigorous work on the wrong question |
| `evidence-commensurability` | v0.3 | Before synthesis | Commensurability | False equivalence between evidence sources |
| `cross-discipline-bridge` | v0.1 | Before import | Structural isomorphism | False analogy between methodological solutions |
| `proof-chain-integrity` | v0.1 | During inference | Chain validity | Locally plausible but globally broken reasoning |
| `heuristic-proof-boundary` | v0.1 | Before concluding | Epistemic classification | Treating evidence as proof |
| `cross-section-consistency` | v0.1 | After all of the above | Document-level coherence | Narrative text inflating or deflating its own declared classifications |

### Constitutional symmetry

> **Skill 5:** *Never begin reasoning before verifying that the question is formulated at the correct level of description for the phenomenon it addresses.*

> **Skill 1:** *Never interpret apparent disagreement as contradiction before assessing comparability.*

> **Skill 2:** *Never transfer a method because two concepts sound similar. Transfer only after identifying the structural problem the method solves.*

> **Skill 3:** *Never accept the conclusion of a multi-step argument before verifying that each step is a necessary consequence of the prior steps.*

> **Skill 4:** *Never treat computational verification, probabilistic argument, or analogical reasoning as proof. Declare epistemic status explicitly.*

> **Skill 6:** *Never accept a document as epistemically consistent if its narrative text makes claims at a higher epistemic status than its own classification sections declare for those same claims.*

### Architectural pattern

```
Epistemological guardrail
         ↓
Reasoning constraint (legitimacy gate before / during / after synthesis)
         ↓
Structured output (Report / Map / Chain Map / Decomposition / Consistency Report)
         ↓
Auditable methodological decision
```

### Deployment sequence

```
Skill 5 — question-frame-audit        → Is the question well-framed?
Skill 1 — evidence-commensurability   → Are the evidence sources comparable?
Skill 2 — cross-discipline-bridge     → Is the methodological transfer legitimate?
Skill 3 — proof-chain-integrity       → Is the reasoning chain intact?
Skill 4 — heuristic-proof-boundary    → What is the epistemic status of the support?
Skill 6 — cross-section-consistency   → Does the text honor its own classifications?
```

Skills 1 and 2 can be applied in either order at Stage 2–3. Skills 3 and 4 are sequential within Stage 4–5. **Skill 6 is always last** — it requires that explicit epistemic classifications exist (produced by Skill 4 or equivalent) before it can operate.

### Why Skill 6 exists: the structural gap in sequential architectures

Skills 1–5 audit specific stages of the reasoning process. They do not guarantee that the narrative prose of a finished document is coherent with the methodology section's own classifications. A model — or a human — can correctly label a claim as `supported-by-analogy` in a status table and then write "reproduces the historical pattern of" in the argument section, three paragraphs later.

This inconsistency is invisible to any individual skill applied sequentially. It becomes visible only with a cross-document pass that compares what the document *declares* about its claims with what the document *says* about them in prose.

```
Individual skill auditing (Skills 1–5):
  [Stage 1] → gate → [Stage 2] → gate → ... → [Stage 5] → gate

Cross-section auditing (Skill 6):
  [All stages completed] → compare methodology ↔ narrative → Consistency Report
```

**Origin:** Skill 6 was identified through an unplanned field test. A socioecological research article produced with Skills 1–5 explicitly applied still contained three instances of vocabulary inflation in narrative sections. The failure that motivated the skill: the document's status table correctly classified "O padrão decisório de datacenters reproduz o das hidrelétricas" as `supported-by-analogy`, but the same phrase appeared verbatim in narrative text — and *reproduzir* implies historical identity, not structural analogy. No prior skill caught this because each audits a specific stage; none is positioned to compare two sections of the same document.

---

## Inconsistency vocabulary (Skill 6)

| Label | Meaning |
|-------|---------|
| `inflation` | Narrative implies higher epistemic status than classification declares |
| `deflation` | Narrative hedges beyond what the classification warrants |
| `scope-expansion` | Narrative applies a claim to a broader domain than the classification scoped |
| `identity-from-analogy` | Narrative uses identity vocabulary for an analogical relationship |
| `universal-from-conditional` | Narrative uses universal quantifiers for a conditional or scoped claim |
| `causal-from-correlational` | Narrative implies causal direction for an associational relationship |
| `consistent` | No inconsistency detected |

---

## Research hypothesis

**Can epistemological guardrail architectures improve the reliability and auditability of AI-assisted scientific reasoning in multi-method, multi-scale, and interdisciplinary research contexts — and in AI-assisted approaches to long-standing open mathematical problems?**

---

## Evaluation status

### evidence-commensurability (v0.3)
- 13 benchmark cases covering 8 distinct failure modes
- 2 priority cases evaluated manually (cases 07b and 12)
- Key finding: skill changes the epistemological sequence of analysis
- Automated benchmark: pending

### cross-discipline-bridge (v0.1)
- 12 benchmark cases (expanded from 5; includes additional positive, caveat, partial-transfer, and negative controls)
- Full 3-condition ablation completed

| Condition | Score | False bridge rate |
|-----------|-------|------------------|
| A — Baseline | 0/21 | 1/5 |
| B — Rule only | 11/21 | 0/5 |
| C — Full skill | 18/21 | 0/5 |

- Key finding: dual-mechanism pattern — rule activates structural reasoning; architecture makes output explicit and auditable
- Replication and automated benchmark: pending

### question-frame-audit (v0.1)
- 10 benchmark cases
- External variants generated
- Status: ready for controlled external testing

### proof-chain-integrity (v0.1)
- 10 benchmark cases
- External variants generated
- Status: ready for controlled external testing

### heuristic-proof-boundary (v0.1)
- 10 benchmark cases
- Empirical-status taxonomy corrected
- External variants generated
- Status: ready for controlled external testing

### cross-section-consistency (v0.1) — NEW
- 10 benchmark cases
- 3 positive controls (including the exact field test case that motivated the skill)
- 3 field-test cases (real failures from the Amazon datacenter article)
- 3 adversarial synthetic cases (causal-from-correlational, scope-expansion, widely-believed inflation)
- 1 boundary case (skill should decline when no classification section exists)
- Status: ready for controlled external testing
- Priority next step: ablation study (baseline / Skill 4 only / full Skill 6)

---

## Files

```
question-frame-audit/
├── SKILL.md
└── evals/

evidence-commensurability/
├── SKILL.md
├── references/
│   ├── examples.md
│   ├── tek-integration.md
│   ├── evidence-systems.md
│   ├── units-and-scales.md
│   ├── constructs.md
│   └── convergence-divergence.md
└── evals/
    └── evals.json

cross-discipline-bridge/
├── SKILL.md
└── evals/
    └── evals.json

proof-chain-integrity/
├── SKILL.md
└── evals/
    └── evals.json

heuristic-proof-boundary/
├── SKILL.md
└── evals/
    └── evals.json

cross-section-consistency/             ← NEW (v0.2)
├── SKILL.md
└── evals/
    └── evals.json

README.md                              — This file (updated v0.2)
(the full preliminary evaluation report is available on request; see ../docs/EVALUATION_SUMMARY.md)
```

---

## Next experiments (updated for v0.2)

### Skills 1–2 (existing)
1. Multi-prompt replication — 3 prompt variants per case, 3 runs each
2. Joint sequential evaluation — both skills applied in sequence
3. Automated benchmark — 18 cases × 3 conditions × 3 runs
4. Domain extension — test on cases outside socioecological research

### Skills 3–5 (in progress)
5. Expand and adversarialize benchmark cases for each skill (target: 15 per skill)
6. Run ablation: baseline / constitutional rule only / full skill
7. Test joint deployment of all five skills on a single complex scenario
8. Test on open mathematical problem cases (Riemann Hypothesis formulations)
9. External pilot across multiple scientific disciplines

### Skill 6 — cross-section-consistency (new)
10. Ablation study: baseline / Skill 4 only / full Skill 6
11. Test whether the skill produces false positives on deliberately consistent documents
12. Cross-domain test: apply to a mathematics paper, a legal brief, and a policy document
13. Test the boundary case: what happens when the model is asked to apply Skill 6 to its own output?

### Family-level experiments
14. Full sequential deployment of all six skills on a single research document
15. Measure whether Skill 6 catches inconsistencies in documents produced *with* Skills 1–5 active (the field test was unplanned; this would be a controlled version of the same experiment)
16. Report failure taxonomy across all six skills — map which skill catches which class of error

---

## Context

This work emerged from doctoral research at PPGCASA/UFAM on the use of AI in environmental and socioecological research (BIODATUM framework). The motivating case — integrating remote sensing data with community perceptions of forest quality — directly informed Skills 1 and 2. Skills 3, 4, and 5 emerged from applying the same guardrail architecture to the structurally different but epistemologically analogous challenge of AI-assisted approaches to open mathematical problems, particularly the Riemann Hypothesis.

**Skill 6 emerged differently.** It was not designed top-down — it was discovered bottom-up, through a field failure. An article produced with all five prior skills still contained systematic vocabulary inflation in narrative sections. The failure was invisible to each individual skill because each audits a specific stage of the reasoning process, not the coherence of the document as a whole. The blind spot is architectural, not individual. Skill 6 closes it.

The unifying insight: language models produce systematic errors at specific points in the reasoning process. Guardrail skills interrupt those errors at the nodes where they occur. A complete family covers the full reasoning pipeline — from question formulation (Skill 5) to conclusion acceptance (Skill 4) to document-level coherence (Skill 6).
