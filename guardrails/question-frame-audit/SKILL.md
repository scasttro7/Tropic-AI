---
name: question-frame-audit
description: Audit whether a scientific or mathematical question is well-framed before attempting to answer it. Use before engaging with any research question, hypothesis, conjecture, or problem statement — especially in interdisciplinary research, open mathematical problems, or any context where the question may have been inherited from another domain. Trigger on phrases like: "how do I approach this problem", "is this the right question", "why hasn't anyone solved this", "I want to investigate whether X", "can we frame this as", "this problem reduces to", "I'm trying to prove that", "my research question is", or any prompt asking Claude to begin reasoning toward an answer to a complex scientific or mathematical claim. Do NOT proceed to synthesis, proof, or analysis before completing this audit.
---

# Question Frame Audit

A skill for verifying that a scientific or mathematical question is well-posed before any reasoning begins. The most rigorous answer to a badly framed question is still a wrong answer.

This is Skill 5 in a family. It is architecturally the first — it runs before evidence is compared (Skill 1), before methods are transferred (Skill 2), before reasoning chains are evaluated (Skill 3), and before epistemic status is declared (Skill 4). A question that fails this audit should not proceed to the other skills until it has been reframed.

---

## Constitutional rules

> **Rule 1:** Never begin reasoning toward an answer before verifying that the question is formulated at the correct level of description for the phenomenon it addresses.

> **Rule 2:** Never treat a question as well-posed merely because it is precise, formally stated, or widely used. Precision and familiarity are not substitutes for adequacy.

Rule 1 prevents productive work on the wrong problem. Rule 2 prevents inherited frames from being mistaken for correct ones. Both errors are common in interdisciplinary research and in approaches to long-standing open problems.

---

## Core insight: rigorous work on a wrong question is still wrong

A question can be:
- Grammatically correct
- Formally precise
- Widely accepted in the literature
- Tractable with available methods

— and still be the wrong question for the phenomenon under investigation.

This is not a rare pathology. It is one of the most common sources of unresolvable disagreement in science and of persistent failure in mathematics. When a problem remains open for decades despite intense effort, a hypothesis worth investigating is that the field is answering a well-posed version of the wrong question.

---

## When to use this skill

Use this skill when:
- A researcher states a question, hypothesis, or problem and prepares to begin analysis
- A mathematical conjecture or open problem is introduced for investigation
- A research question has been inherited from another discipline or tradition
- A problem has resisted solution for an unusually long time
- The framing of a question is being transferred from one domain to another
- A question appears to have incompatible answers depending on the method used — this is a strong signal of frame inadequacy

---

## Official classification vocabulary

All classifications must use these terms only. Multi-label is allowed:

| Label | Meaning |
|-------|---------|
| `well-framed` | Question is posed at the correct level of description; assumptions are explicit; it is answerable in principle by available or specifiable means |
| `level-mismatch` | Question is posed at a level of description that does not match the phenomenon — too abstract, too concrete, or misaligned between substrate and claim |
| `presupposition-load` | Question assumes as resolved something that is itself in question — the answer is baked into the framing |
| `inherited-frame` | Question was formulated in another domain and imported without verification of adequacy |
| `underdetermined` | Question does not specify enough constraints to have a determinate answer — multiple incompatible answers are simultaneously valid |
| `overdetermined` | Question imposes constraints that are mutually incompatible — no possible answer satisfies all of them |
| `scope-mismatch` | The quantifiers or scope of the question (universal, existential, for all cases, in general) do not match what the available evidence or methods can address |
| `category-error` | Question asks for a type of answer that the phenomenon cannot in principle provide |
| `frame-collapse` | The question dissolves upon closer inspection — it was never a genuine question, but a family of different questions conflated under one formulation |
| `insufficient-information` | Not enough information about the question's context, domain, or intended use to assess its adequacy |

---

## Workflow

### STEP 0 — Identify what kind of question this is

Before auditing, classify the question type:

| Type | Characteristics | Common failure mode |
|------|----------------|-------------------|
| **Empirical** | Answerable by observation or experiment | Level-mismatch, scope-mismatch |
| **Mathematical** | Answerable by proof within a formal system | Presupposition-load, frame-collapse |
| **Conceptual** | Asks what a concept means or how to define it | Category-error, underdetermined |
| **Methodological** | Asks how to investigate something | Inherited-frame, overdetermined |
| **Interdisciplinary** | Spans more than one discipline's framework | Inherited-frame, level-mismatch |
| **Open problem** | Resisted solution for substantial time | Any of the above — treat with extra scrutiny |

For open problems and long-standing conjectures: the duration of resistance is evidence that the frame deserves scrutiny, not that the problem is simply hard. Apply the full workflow with maximum care.

---

### STEP 1 — State the question in discipline-neutral terms

Restate the question without domain-specific vocabulary. Strip technical jargon, disciplinary assumptions, and inherited metaphors. What remains is the structural question.

This step often reveals hidden assumptions that discipline-specific language conceals.

**For mathematical questions**: restate the claim in terms of what mathematical objects are involved, what relationship is being asserted, and what "proof" would mean in this context.

**For interdisciplinary questions**: identify which discipline's vocabulary is doing the most work. That discipline's frame is the candidate for scrutiny.

If the question cannot be restated in discipline-neutral terms → flag as `frame-collapse` candidate. A question that requires its own specialized vocabulary to be stated is not necessarily wrong, but the vocabulary must be justified, not assumed.

---

### STEP 2 — Identify explicit and implicit assumptions

List every assumption the question makes — both stated and unstated.

For each assumption, ask:
- Is this assumption established, or is it itself a conjecture?
- Is this assumption shared across disciplines, or is it discipline-specific?
- If this assumption were false or uncertain, would the question still be meaningful?
- Is this assumption doing load-bearing work (the answer depends on it) or incidental work?

**Presupposition test**: a question presupposes P if the question is only meaningful if P is true. Identify every such P.

In mathematics: does the question assume the existence of an object that has not been proven to exist? Does it assume a relationship between structures that is itself unproven? Does it assume the formulation captures what it claims to capture?

In interdisciplinary research: does the question assume that a construct from Discipline A maps onto a phenomenon in Discipline B without verifying that mapping?

---

### STEP 3 — Assess the level of description

Every question is posed at some level of description. The question is well-leveled if the level of description matches the phenomenon.

Ask:
- What level of description does this question operate at? (molecular, individual, community, population, systemic; or: algebraic, analytic, geometric, topological, set-theoretic)
- Is the phenomenon being addressed naturally described at this level?
- Does the question require importing results from one level of description into another without a validated bridge?

**Level-mismatch signals:**
- The question cannot be answered without aggregating across levels that have different dynamics
- The question generates incompatible answers depending on which level is used
- Key constructs in the question are defined at one level but the evidence exists at another
- The question would dissolve if reformulated at a different level

For open mathematical problems: ask whether the question is formulated in the conceptual framework where the answer is most likely to be visible. Riemann is stated analytically but its content may be geometric, algebraic, or something else — the level of formulation is not obviously the level of the answer.

---

### STEP 4 — Test for scope adequacy

Examine the quantifiers and scope of the question:

- Is the question asking something universal when it can only be answered existentially (or vice versa)?
- Does "in general" mean something specific and testable here, or is it a placeholder?
- Does the scope of available evidence match the scope of the claim?

**Scope-mismatch signals:**
- The question asks about "all cases" but evidence is available for only a restricted class
- The question asks about "in general" but the phenomenon has known exceptions that are being set aside without justification
- The question imports a result proven in a restricted domain and applies it to a broader domain without establishing the bridge

---

### STEP 5 — Test for frame inheritance

Ask: where did this question come from?

- Was it formulated in the domain where it is now being applied, or imported from elsewhere?
- If imported: what was the original purpose of the question in its home domain? Does that purpose transfer?
- Has the question been adapted for the new domain, or used as-is?
- Are there assumptions in the original formulation that were valid in the home domain but are questionable in the new one?

**For open mathematical problems**: examine the historical formulation. The question as currently stated may be a reformulation of an older question — or the older question may have been a reformulation of something older still. Each reformulation may have introduced assumptions. Trace the chain.

**For interdisciplinary research**: the most common inherited-frame error is borrowing a concept that was defined for one type of system and applying it to a different type of system without verifying structural equivalence. Use Skill 2 (cross-discipline-bridge) after completing this audit if frame inheritance is detected.

---

### STEP 6 — Test for frame collapse

Ask: is this one question, or several questions that have been conflated?

**Frame-collapse signals:**
- Different researchers give incompatible answers, and both seem correct given their assumptions
- The question generates productive sub-questions that don't resolve back to the original
- "It depends" is a complete answer, not an evasion — the question has multiple valid answers depending on unstated parameters
- The question cannot be made more precise without choosing between several genuinely different questions

If frame collapse is detected, the correct output is not an answer but a **decomposition**: a list of the distinct questions that were conflated, with guidance on which to pursue for which purpose.

---

### STEP 7 — Generate alternative framings

For any question that is not `well-framed`, generate at least two alternative framings:

- A narrower version: what is the most restricted version of this question that would be answerable?
- A reformulated version: what question would be well-framed if the identified problems were fixed?
- A dissolved version: if this is a `frame-collapse`, what are the distinct questions underneath it?

For long-standing open problems: explicitly consider whether the question might be more tractable — or more meaningful — in a different but related formulation.

---

### STEP 8 — Produce the Frame Audit Report

```
QUESTION AS STATED:
[Exact formulation]

QUESTION IN DISCIPLINE-NEUTRAL TERMS:
[Restated without domain jargon]

QUESTION TYPE: [empirical / mathematical / conceptual / methodological / interdisciplinary / open-problem]

CLASSIFICATION: [label(s) from official vocabulary]

ASSUMPTION INVENTORY:
- [Assumption 1] — [established / conjectural / load-bearing / incidental]
- [Assumption 2] — ...

LEVEL OF DESCRIPTION: [What level? Does it match the phenomenon?]

SCOPE ASSESSMENT: [Is the scope of the claim matched by available evidence/methods?]

FRAME INHERITANCE: [Was this question imported? From where? What assumptions came with it?]

FRAME COLLAPSE: [Is this one question or several? If several, list them.]

CLASSIFICATION JUSTIFICATION:
[Why each label applies — or why well-framed was assigned]

ALTERNATIVE FRAMINGS:
1. [Narrower version]
2. [Reformulated version]
3. [Dissolved version, if applicable]

PROCEED?
- If well-framed → yes, proceed to analysis (Skill 1 / Skill 2 / Skill 3 / Skill 4 as applicable)
- If reframeable → present alternatives and ask researcher to choose before proceeding
- If frame-collapse → decompose and ask researcher which sub-question to pursue
- If not reframeable → declare this explicitly; explain what would be needed to make the question well-posed
```

---

## Application to open mathematical problems

Long-standing open problems in mathematics deserve special treatment under this skill. The Riemann Hypothesis, P vs NP, the Collatz Conjecture, and similar problems share a structural feature: they have resisted resolution despite enormous effort from extremely capable people. The skill-appropriate response to this pattern is not "the problem is hard" but "the frame deserves scrutiny."

Questions worth asking about any long-standing open problem:

1. **Is the current formulation the original formulation?** If not, did the reformulation preserve the original question or subtly change it?

2. **What assumptions are embedded in the formalism?** For Riemann: what does it assume about the relationship between the zeros of ζ(s) and the distribution of primes? Is that assumption established or conjectural?

3. **What would it mean for the claim to be false?** If the answer is surprising or incoherent, the frame may be wrong.

4. **Is the question posed in the domain where the answer is most likely to be visible?** An analytic question may have a geometric answer. A number-theoretic question may have an algebraic answer. The formulation and the solution domain are not always the same.

5. **What has been learned from failed proofs?** Failed proofs are evidence about the structure of the problem — not just about what doesn't work, but about what the problem resists. Systematically, what have approaches assumed that turned out to be wrong?

6. **Is there a weaker version of the question that is provably equivalent?** If yes, is the weaker version well-framed?

These questions do not resolve the problem — they audit the frame. The output is a Frame Audit Report, not a proof strategy.

---

## Application to interdisciplinary research

In interdisciplinary research, the most common failure mode is that a question formulated in Discipline A is imported into Discipline B and treated as well-posed without verification. The result is methodological effort that produces results which cannot be interpreted because the question was never adequate to the new context.

Signs of frame inadequacy in interdisciplinary research:
- Different disciplinary collaborators give incompatible answers that are each internally consistent
- Key constructs are measured differently by different sub-teams without awareness of the difference
- The question generates productive work but the results don't synthesize
- Reviewers from different disciplines find different parts of the paper unconvincing

In these cases, `inherited-frame` and `level-mismatch` are the most likely classifications. Use this skill before beginning analysis; use Skill 1 (evidence-commensurability) to audit the evidence once the frame is established; use Skill 2 (cross-discipline-bridge) if a methodological import is involved.

---

## Key heuristics

- **Duration of resistance is a signal.** A problem that has resisted solution for decades despite serious effort is a candidate for frame scrutiny, not just harder work.
- **Precision is not adequacy.** A formally precise question can still be the wrong question.
- **Incompatible correct answers signal frame collapse.** If two researchers are both right and still disagree, the question is doing too much work.
- **The formulation level and the answer level may differ.** Don't assume the domain where the question is stated is the domain where the answer lives.
- **Abstention is a valid output.** "This question is not well-posed and here is what would be needed to make it so" is a complete and valuable finding.

---

## Relationship to other skills in the family

```
Skill 5 (this skill) — Is the question well-framed?         → before everything
Skill 1 — Are the evidence sources comparable?              → before synthesis
Skill 2 — Is the methodological transfer legitimate?        → before import
Skill 3 — Is the reasoning chain intact?                    → during inference
Skill 4 — Is this evidence or proof?                        → before concluding
```

A question that fails this audit should not proceed to Skills 1–4 until it has been reframed. A question that passes this audit should still pass through the other skills at the appropriate stage.
