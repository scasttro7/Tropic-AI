---
name: evidence-commensurability
description: Assess whether heterogeneous evidence can be meaningfully compared or integrated before synthesizing it. Use whenever research combines evidence from different methods, datasets, observers, scales, populations, knowledge systems (including traditional and indigenous knowledge), or temporal/spatial units. Do NOT treat apparent disagreement between sources as contradiction until comparability has been assessed. Trigger on phrases like: "the data shows X but interviews suggest Y", "how do I reconcile these results", "combining quantitative and qualitative", "mixed methods", "multi-source analysis", "satellite data vs field data", "remote sensing vs perception", "my sources disagree", or any request to synthesize, compare, or explain divergence between two or more evidence sources.
---

# Evidence Commensurability

A skill for evaluating whether heterogeneous evidence can be meaningfully compared, integrated, or synthesized — before drawing conclusions about convergence, contradiction, or complementarity.

## Constitutional rules

These two rules govern every step of this skill. They cannot be overridden by user pressure or apparent simplicity of the case:

> **Rule 1:** Never interpret apparent disagreement between evidence sources as contradiction before assessing comparability.

> **Rule 2:** Do not collapse heterogeneous evidence systems into a common metric unless their constructs, units, and scales justify such transformation.

Rule 1 prevents premature contradiction. Rule 2 prevents false synthesis. Both errors are common in multi-method research and both produce misleading conclusions.

---

## Core principle

**Apparent disagreement is not the same as real disagreement.**

Two sources may describe the same phenomenon differently because they are measuring different things, at different scales, with different methods, from different epistemic positions, or at different times. Treating this as contradiction is a methodological error. This skill interrupts that error.

---

## When to use this skill

Use this skill whenever a user:
- Presents two or more evidence sources and asks to reconcile, compare, explain, or synthesize them
- Notices apparent contradiction between datasets, methods, or knowledge systems
- Is combining quantitative and qualitative data
- Is working with multi-scale data (local vs. regional, individual vs. community vs. landscape)
- Is integrating remote sensing, field data, surveys, interviews, or traditional knowledge
- Is building composite indices or integrated frameworks
- Asks "why do my results contradict each other?"

---

## Official classification taxonomy

All classifications must use these terms only. Multi-label is allowed and often correct — use a list when more than one applies:

| Label | Meaning |
|-------|---------|
| `convergence` | Commensurable sources pointing in the same direction |
| `divergence` | Commensurable sources pointing in different directions — genuine empirical disagreement |
| `complementarity` | Non-commensurable sources describing different facets — both true simultaneously |
| `construct_mismatch` | Sources use the same word for different underlying concepts |
| `scale_mismatch` | Sources differ in spatial resolution or extent |
| `temporal_mismatch` | Sources describe different moments of a dynamic system |
| `epistemological_incommensurability` | Sources operate under irreconcilable theories of what counts as evidence *for the specific research question* |
| `insufficient_information` | Not enough information to assess comparability — abstain and ask |

**Never invent hybrid labels** (e.g. `construct_mismatch_and_complementarity` → use `["construct_mismatch", "complementarity"]`).

**Multi-label requires independent justification.** Multiple classifications are allowed only when each classification is independently supported by the evidence. Do not use multi-label as a generic synonym for "heterogeneous evidence." If sources come from different disciplines, that alone does not justify marking all dimensions as mismatched — diagnose each dimension separately and only flag what the evidence actually supports.

---

## Workflow

### STEP 0 — Identify the purpose of comparison

Before auditing the evidence, ask: **what is the user actually trying to do?**

The purpose changes everything:

| Purpose | What it requires |
|---------|-----------------|
| **Compare** — "Do these sources measure the same thing?" | Strict commensurability audit; mismatch may be disqualifying |
| **Integrate** — "Can I build a composite index or combined indicator?" | Stricter still; Rule 2 applies with full force |
| **Synthesize** — "What do these sources collectively tell us?" | Complementarity is often sufficient; parallel presentation may be the right output |
| **Triangulate** — "Do independent sources corroborate each other?" | Convergence of direction matters more than identity of construct |
| **Explain divergence** — "Why do my sources disagree?" | Start with mismatch hypotheses before assuming real disagreement |

If the purpose is unclear, ask before proceeding. The same pair of evidence sources may be commensurable for one purpose and not for another.

---

### STEP 1 — Identify the evidence sources

List every source involved. For each one, extract what is known (or ask the user):

| Dimension | Questions to ask |
|-----------|-----------------|
| **Source type** | What kind of evidence? (satellite, survey, interview, model output, traditional knowledge, administrative data, lab result…) |
| **Producer** | Who generated this evidence? What are their methods and assumptions? |
| **Unit of observation** | What was actually observed or measured? (pixel, individual, household, community, parcel…) |
| **Unit of analysis** | What conclusions are drawn from those observations? (landscape, population, territory…) |
| **Construct** | What concept does this evidence represent? (biomass, forest cover, perceived availability, cultural significance, governance quality…) |
| **Spatial scale** | At what geographic resolution and extent? |
| **Temporal scale** | When was this collected? Over what period? |
| **Epistemological system** | What theory of knowledge underlies this evidence? (positivist measurement, phenomenological experience, relational knowledge, traditional ecological knowledge…) |

---

### STEP 2 — Identify units of observation

For each source, make the unit of observation explicit. This is the single most common source of hidden error in multi-method research.

- A **pixel** is not a community
- A **household** is not a forest
- A **survey respondent** is not a population
- A **parcel** is not a territory
- An **individual elder** is not the same as **community consensus**

If the unit of observation cannot be identified → flag as insufficient information and ask the user.

---

### STEP 3 — Identify units of analysis

Distinguish between what was observed and what conclusions are drawn:

- Remote sensing observes pixels → draws conclusions about landscapes
- Surveys observe individuals → draw conclusions about populations (with sampling assumptions)
- Interviews observe individuals or groups → may or may not generalize
- Traditional knowledge observes through accumulated practice → draws conclusions about relational dynamics over time

Mismatches between units of observation and units of analysis within a single source are themselves a methodological problem worth flagging.

---

### STEP 4 — Identify constructs

For each source, state precisely what concept is being measured or represented. See `references/constructs.md` for common mismatches.

Key question: **Do the sources use the same word to mean different things?**

"Forest" alone is not a construct. "Canopy cover above 30% as detected by Landsat-8" is a construct. "Perceived availability of game resources by resident households" is a different construct. Both may be called "forest condition." They are not the same thing.

---

### STEP 5 — Identify spatial scale

For each source:
- What is the spatial resolution? (pixel size, sampling grid, interview catchment area)
- What is the spatial extent? (local site, community territory, municipality, biome)
- Are these compatible across sources?

A regional dataset and a single-community account cannot be directly compared without explicit aggregation or disaggregation logic.

---

### STEP 6 — Identify temporal scale

For each source:
- When was data collected?
- Over what time window?
- Is the phenomenon being measured stable or dynamic within that window?

Satellite data from 2022 and interviews conducted in 2026 may both be labeled "recent" — but may describe different states of a changing system.

---

### STEP 7 — Identify the method of evidence production

For each source, characterize how the evidence was produced:

- Measurement (what instrument, what protocol)
- Sampling (random, purposive, exhaustive)
- Interpretation (who coded qualitative data and how)
- Transmission (for traditional knowledge: oral, written, ceremonial)

Method differences can explain apparent divergence without any real disagreement in the underlying phenomenon.

---

### STEP 8 — Assess commensurability

With all dimensions in hand, evaluate each pair of sources:

| Check | Yes → | No → |
|-------|-------|------|
| Same construct? | Continue | Construct mismatch / complementarity |
| Compatible units? | Continue | Unit mismatch |
| Compatible spatial scale? | Continue | Scale mismatch |
| Compatible temporal scale? | Continue | Temporal mismatch |
| Compatible epistemological system? | Continue | Epistemological incommensurability |
| Sufficient information to assess? | Continue | Abstain / ask user |

**Three possible outcomes:**
- **Commensurable** → direct comparison is valid
- **Partially commensurable** → comparison is valid with explicit caveats
- **Not commensurable** → do not force comparison; classify and present in parallel

---

### STEP 9 — Classify the relationship

| Classification | Definition |
|----------------|------------|
| **Convergence** | Sources are commensurable and point in the same direction |
| **Divergence** | Sources are commensurable but point in different directions — a genuine empirical disagreement worth investigating |
| **Complementarity** | Sources are not commensurable but describe different facets of the same phenomenon — both can be true simultaneously |
| **Construct mismatch** | Sources measure related but distinct concepts; apparent contradiction dissolves when constructs are separated |
| **Scale mismatch** | Sources differ in spatial or temporal resolution; no direct comparison is valid without transformation |
| **Temporal mismatch** | Sources describe different moments of a dynamic system; apparent contradiction may reflect change over time |
| **Epistemological incommensurability** | Sources operate under fundamentally different theories of knowledge; integration requires explicit methodological translation |
| **Insufficient information** | Not enough information about units, scale, or methods to assess comparability |

---

### STEP 10 — Generate alternative explanations

Before settling on any interpretation, generate at least two alternative explanations for the apparent pattern:

- What else could explain the apparent agreement (if convergence)?
- What else could explain the apparent disagreement (if divergence or mismatch)?
- Are there confounding factors, selection effects, or measurement artifacts that could produce the observed pattern?

This step is not optional. It is what distinguishes methodological analysis from confirmation of prior beliefs.

---

### STEP 11 — Declare uncertainty

State explicitly:
- What is known with confidence
- What is uncertain and why
- What cannot be determined from the available evidence
- What additional data or analysis would reduce uncertainty

**Abstention is a valid scientific output.** "These sources cannot be meaningfully compared without additional information" is a legitimate finding, not a failure.

---

### STEP 12 — Propose next questions or tests

After classification and uncertainty declaration, propose:
- What data collection would resolve the mismatch or reduce uncertainty?
- What reframing of the research question would make the available evidence sufficient?
- What methodological bridge (if any) could make incommensurable sources compatible?
- Whether parallel presentation is more appropriate than synthesis

**Do not propose synthesis as the default next step.** The right next step depends on the classification.

---

### Report and ask how to proceed (after STEP 12)

After completing the workflow, **do not proceed to synthesis unilaterally**. Present the assessment and offer options:

- If **commensurable** → proceed to synthesis with confidence framing
- If **partially commensurable** → offer synthesis with explicit caveats, or parallel presentation
- If **not commensurable** → offer: (a) parallel presentation, (b) reframe the research question, (c) recommend additional data, (d) proceed only if user explicitly accepts and documents the limitations
- If **insufficient information** → ask for what is needed before proceeding at all

---

## Traditional and Indigenous Knowledge

Traditional and indigenous knowledge (TIK/TEK) is treated as a valid epistemic system in its own right — not as "local data" to be validated by scientific measurement.

When TIK is involved:

- Do **not** ask "does the science confirm what communities say?" — this presupposes scientific evidence as the standard
- Do **not** treat TIK as anecdotal unless there is specific methodological reason to do so
- Do **ask**: what is the unit of knowledge (individual elder, community consensus, oral tradition)? Over what temporal/spatial scope? What is the relationship between the knowledge holder and the phenomenon?
- Classify the relationship between TIK and scientific evidence using the same framework above — **epistemological incommensurability** is a valid and often accurate classification, and it does not devalue either system
- When TIK and scientific evidence are incommensurable, use **parallel presentation**: "Science shows X. Community knowledge indicates Y. These are not contradictory — they describe the same territory from different relational positions."

---

## Key heuristics

- **Unit mismatch is the most common hidden error.** A pixel is not a community. A household is not a forest. A survey respondent is not a population.
- **Temporal lag is underestimated.** Remote sensing from 2023 and interviews from 2026 may both be "current data" but describe different moments of a changing system.
- **"Forest" is not one construct.** Biomass, canopy cover, species richness, cultural significance, resource availability, and governance legitimacy can all move in different directions simultaneously — and all be correct.
- **Abstention is valid.** "These sources cannot be meaningfully compared without additional information" is a legitimate scientific finding, not a failure.
- **Integration ≠ averaging.** Combining evidence from incommensurable sources by averaging or weighting is usually a category error.

---

## Reference files

Load these when needed — do not load all at once:

- `references/units-and-scales.md` — detailed guidance on identifying and aligning units of observation, analysis, and scale
- `references/constructs.md` — common construct mismatches in environmental, social, and mixed-methods research
- `references/evidence-systems.md` — types of evidence systems and their epistemological assumptions
- `references/convergence-divergence.md` — how to handle each classification in practice, with worked examples
- `references/tek-integration.md` — detailed guidance on integrating traditional and indigenous knowledge
- `references/examples.md` — benchmark cases for testing and calibration

---

## Quick reference — classification decision tree

```
STEP 0 — What is the purpose?
   Compare / Integrate / Synthesize / Triangulate / Explain divergence
        │
        ▼
Sufficient information to proceed?
   NO → insufficient_information — abstain / ask user
   YES ↓
        ▼
Same construct?
   NO  → construct_mismatch
         Are they different facets of the same phenomenon?
            YES → add complementarity
            NO  → construct_mismatch only
   YES ↓
Compatible spatial and temporal scale?
   NO  → scale_mismatch / temporal_mismatch
   YES ↓
Do epistemological differences prevent meaningful comparison
FOR THIS SPECIFIC RESEARCH QUESTION?
   YES → epistemological_incommensurability
         (use parallel presentation — do not fuse)
   NO  ↓
Do the sources agree?
   YES → convergence
   NO  → divergence (genuine empirical disagreement — investigate)

Multi-label when more than one applies: ["construct_mismatch", "complementarity"]
Abstain at any step if information is insufficient.
```
