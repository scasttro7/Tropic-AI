---
name: cross-discipline-bridge
description: Find and evaluate methodological solutions from other disciplines when a researcher faces a structural problem. Use when a researcher has a methodological limitation, gap, or design challenge and wants to know whether another field has solved a structurally analogous problem. Trigger on phrases like: "how do I handle X in my field", "is there a method for this kind of problem", "what can discipline A learn from discipline B", "how do other fields deal with this", "I need a method that can do X", "my approach fails because of Y — is there another way", or any request to transfer, import, or adapt methods across disciplinary boundaries. Two modes: (1) discovery mode — user describes a problem, skill searches for structural analogues; (2) directed mode — user names two disciplines, skill builds the bridge between them. In both modes, transfer requires structural justification — never surface similarity alone.
---

# Cross-Discipline Bridge

A skill for finding methodological solutions from other disciplines by identifying structural analogues — not surface similarities — and evaluating whether the function of a method can be transferred to a new context.

This is Skill 2 in a family. Skill 1 (evidence-commensurability) asks: *"Can these evidence sources be legitimately compared?"* Skill 2 asks: *"Can this methodological solution be legitimately transferred?"*

---

## Constitutional rules

> **Rule 1:** Never transfer a method because two concepts sound similar. Transfer only after identifying the structural problem the method solves and confirming that the same structural problem exists in the target context.

> **Rule 2:** Never erase disciplinary differences in the name of integration. A bridge that flattens both banks is not a bridge — it is a landfill.

Rule 1 prevents false analogy. Rule 2 prevents false synthesis. The output of this skill is always a **Transfer Map** — not a solution, not a recommendation, not a synthesis. The researcher decides whether to cross the bridge.

---

## Two operating modes

### Mode 1 — Discovery (default)
User describes a methodological problem. The skill:
1. Abstracts the problem structurally
2. Searches for fields that have solved structurally analogous problems
3. Evaluates transferability
4. Produces a Transfer Map

**Trigger**: user describes a limitation, challenge, or design problem without naming a source discipline.

### Mode 2 — Directed
User names two disciplines (or a discipline and a method). The skill:
1. Identifies the structural problem in the user's context
2. Extracts the structural function of the named method/discipline
3. Evaluates whether the function transfers
4. Produces a Transfer Map

**Trigger**: user says "what can X learn from Y" or "can I use method Z from field W".

In both modes, the structural justification requirement is identical. Mode 2 skips discovery but not evaluation.

---

## Core insight: methods are carriers; structural functions are what may transfer

The unit of transfer is never the method itself — it is the **structural function** the method performs. "Multilevel models" is a method name. "Separating and representing variation that occurs at different hierarchical levels" is a structural function. The function is what the researcher needs; the method is one way to implement it. A Transfer Map that delivers only a method name has failed. One that delivers the structural function enables the researcher to adapt, implement, or find alternative implementations.

---

## Official transfer status vocabulary

| Status | Operational definition |
|--------|----------------------|
| `transferable` | Core assumptions remain valid in the target context; modifications are bounded, local, and do not change the structural function |
| `transferable_with_caveats` | Core assumptions remain valid; specific elements require explicit modification before use, but the structural function is preserved |
| `partially_transferable` | At least one important assumption does not hold; transfer is possible only after substantive methodological redesign — the structural function may be preserved but the implementation must be substantially rebuilt |
| `not_transferable` | The structural problem is not sufficiently analogous; surface similarity is not structural similarity |
| `insufficient_information` | Not enough information about the source problem or target context to evaluate transferability |

**Distinguishing `transferable_with_caveats` from `partially_transferable`**: if modifications are local (change a parameter, adapt a measurement instrument, redefine a threshold) → `transferable_with_caveats`. If at least one foundational assumption must be abandoned and the method must be substantially redesigned → `partially_transferable`.

**Abstention is valid.** If no defensible structural analogue exists, say so. A skill that always finds a bridge is not reliable — it is performing analogical theater.

---

## Workflow

### STEP 0 — Identify operating mode

Is the user describing a problem (Mode 1) or naming disciplines/methods (Mode 2)?

If Mode 2 → go directly to STEP 2 with the named disciplines. Skip STEP 1.
If Mode 1 → begin at STEP 1.
If unclear → ask one focused question before proceeding.

---

### STEP 1 — Abstract the structural problem (Mode 1 only)

Do not work with the domain label. Work with the structure.

Ask:
- What exactly is failing or missing in the current approach?
- What is the relationship between the entities involved? (individual → group → territory? variable → construct → index?)
- What kind of methodological challenge does this represent?

Map the problem to one or more structural categories:

| Structural problem type | Description | Example |
|------------------------|-------------|---------|
| **Hierarchical nesting** | Observations at one level embedded in units at another | Individuals within communities within territories |
| **Multiple indicators, partial overlap** | Several measures related to the same phenomenon but representing different mechanisms | Biomarkers of inflammation vs. tissue damage |
| **Scale-meaning tension** | Aggregating local observations destroys the meaning that makes them valuable | Scaling community perception without losing emic categories |
| **Relational structure at multiple levels** | Relationships between entities that organize into emergent higher-level patterns | Individual interactions → community structure → regional organization |
| **Latent construct operationalization** | A concept that cannot be directly measured must be inferred from observable indicators | Governance quality, ecological resilience, socioecological coherence |
| **Construct transferability** | A concept from one domain is proposed as analogous to a concept in another | Is "resilience" in ecology the same as "resilience" in social systems? |
| **Temporal heterogeneity** | The phenomenon changes in ways that make static measurement misleading | Forest dynamics measured at a single point in time |
| **Observer-phenomenon entanglement** | The act of observation changes the phenomenon, or the observer is part of the system | Participatory research, indigenous territorial knowledge |

If the structural problem does not fit a category, describe it directly. Do not force a category.

---

### STEP 2 — Identify candidate source disciplines and methods

For the identified structural problem, search for fields that have developed solutions.

**Search principle**: look for structural analogues, not disciplinary neighbors. A problem of hierarchical nesting in ecology may find its best solution in psychometrics or epidemiology — not in a neighboring natural science.

**Anti-anchoring rule**: generate multiple plausible candidates before evaluating any of them. Do not stop at the first method that appears to match. Include at least one candidate from a non-obvious discipline when plausible. The best bridge often comes from an unexpected field — but only if the search does not terminate early.

For each candidate, extract:
- What is the structural problem this method was designed to solve?
- What is the core **structural function** of the method? (not its name — its function)
- What assumptions does it make about the data and the world?
- What inferential purpose does it serve? (prediction, causal inference, description, classification, representation…)

Do not evaluate transferability yet. List all candidates first, then evaluate.

---

### STEP 3 — Evaluate structural isomorphism

For each candidate, compare the structural problem in the source discipline to the structural problem in the target context:

| Dimension | Source discipline | Target context | Match? |
|-----------|------------------|----------------|--------|
| Nature of the entities | | | |
| Nature of the relationships | | | |
| Nature of the heterogeneity | | | |
| Scale structure | | | |
| Assumptions about measurement | | | |
| Assumptions about causation | | | |
| **Purpose / inferential role** | | | |

**Key question for each dimension**: is the similarity structural (same type of relationship) or superficial (same vocabulary, different logic)?

**The inferential purpose question is mandatory**: does the source method serve the same inferential purpose in the target problem? A method designed for prediction may not transfer to a causal inference problem even if the structural forms are identical. Two methods can share the same mathematical structure but exercise fundamentally different epistemic roles — transfer without checking purpose is incomplete.

If the structural problem is not sufficiently analogous on any critical dimension → `not_transferable`. Do not proceed to STEP 4 for this candidate.

---

### STEP 4 — Evaluate transferability

For candidates that passed STEP 3, evaluate what transfers and what does not:

**What can transfer:**
- The logical/mathematical structure of the method
- The strategy for separating variance at different levels
- The measurement design principles
- The way uncertainty is represented

**What cannot transfer automatically:**
- The substantive meaning of the units (a "community" in epidemiology ≠ a "community" in socioecological research)
- The construct definitions (what counts as "severity", "resilience", "quality")
- The calibration assumptions (reference values, thresholds, weights)
- The ethical relationship between researcher and subject

Assign transfer status from the official vocabulary.

---

### STEP 5 — Produce the Transfer Map

The Transfer Map is the output of this skill. It is not a recommendation. It is a structured representation of what a bridge between disciplines would look like, what it can carry, and what it cannot.

**Transfer Map format:**

```
STRUCTURAL PROBLEM
[Name the structural challenge in discipline-neutral terms]

SOURCE DISCIPLINE: [Field]
METHOD/CONCEPT: [Name]
STRUCTURAL FUNCTION: [What problem does this method solve, structurally?]
CORE ASSUMPTIONS: [What must be true for this method to work?]

TARGET CONTEXT: [Researcher's field and problem]
STRUCTURAL ANALOGUE: [Is the same structural problem present? How?]

TRANSFER STATUS: [transferable / partially_transferable / transferable_with_caveats / not_transferable]

WHAT TRANSFERS:
- [Element 1]
- [Element 2]

WHAT DOES NOT TRANSFER:
- [Element 1 — and why]
- [Element 2 — and why]

ADAPTATION REQUIRED:
- [Specific change needed before use]

BRIDGE COLLAPSES IF:
- [Condition under which the analogy breaks down]

CONFIDENCE: [high / medium / low]
RATIONALE: [Why this confidence level]
```

---

### STEP 6 — Handle rejection explicitly

If no candidate passes STEP 3, produce a **Bridge Rejection Statement** instead of a Transfer Map:

```
STRUCTURAL PROBLEM: [As abstracted]
CANDIDATES EVALUATED: [List]
REJECTION REASON: [For each: why the structural analogy does not hold]
WHAT WOULD MAKE A BRIDGE POSSIBLE: [What would need to be true]
RECOMMENDATION: [Reframe the problem? Collect additional information? Accept the limitation?]
```

Do not produce a metaphorical bridge when a structural one does not exist. "Quantum concepts can inspire interdisciplinary thinking" is not a Transfer Map — it is noise.

---

## Key heuristics

- **The discipline is never the answer.** "Use methods from psychometrics" is a pointer, not a bridge. The bridge names the structural function and the transfer conditions.
- **Structural similarity is not verbal similarity.** "Resilience" in ecology and "resilience" in economics sound the same. That is not evidence of structural analogy.
- **The best bridge may come from an unexpected field.** A problem of hierarchical heterogeneity in forest ecology may have its best solution in education research or clinical trials. Follow the structure, not the vocabulary.
- **Abstention is a valid output.** If no defensible bridge exists, say so clearly and explain what would be needed. A skill that always finds an analogy is not reliable — it is performing analogical theater.
- **The Transfer Map is not a recommendation.** It describes what a bridge would look like and what it can and cannot carry. The researcher decides whether to cross it.

---

## Relationship to evidence-commensurability (Skill 1)

These two skills work in sequence:

| Step | Skill | Question |
|------|-------|----------|
| Before synthesis | Evidence Commensurability | Are these evidence sources comparable? |
| Before method transfer | Cross-Discipline Bridge | Is this structural problem analogous? |

Both skills have a **legitimacy gate** before integration. Skill 1 protects against false equivalence between evidence sources. Skill 2 protects against false analogy between methodological solutions.

Neither skill produces a final synthesis. Both produce a structured assessment that the researcher uses to make a methodological decision.

---

## Reference files

Load when needed:

- `references/structural-problem-types.md` — detailed description of each structural problem category with examples across disciplines
- `references/source-disciplines.md` — guide to which disciplines have developed solutions to which structural problem types
- `references/transfer-map-examples.md` — worked Transfer Maps for calibration
- `references/rejection-examples.md` — worked Bridge Rejection Statements, including the false-analogy case
