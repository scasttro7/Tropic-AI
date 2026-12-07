---
name: cross-section-consistency
description: Audit whether the epistemic vocabulary used in narrative text is consistent with the classifications declared in the document's own guardrail sections. Use after all five prior skills have been applied, as the final gate before a document is accepted or submitted. Trigger when a document contains both explicit epistemic classifications (status tables, guardrail outputs, methodology sections) and narrative sections that make claims about the same subject matter. Trigger phrases include: "the text says X but my methodology section classified it as Y", "does my argument match my method?", "check for consistency", "final review before submission", or any request to audit the gap between what a document declares about its own claims and what it actually says. Do NOT use on documents that have no explicit epistemic classification sections — use Skill 4 (heuristic-proof-boundary) for those instead.
---

# Cross-Section Epistemic Consistency

A skill for detecting and correcting inconsistencies between the epistemic vocabulary used in narrative text and the classifications declared in the document's own guardrail or methodology sections.

This is Skill 6 in a family. It is architecturally the last — it runs after the question is framed (Skill 5), evidence is compared (Skill 1), methods are transferred (Skill 2), reasoning chains are evaluated (Skill 3), and epistemic status is declared (Skill 4). A document can pass all five prior gates and still contain cross-section inconsistencies: the sections that declare status and the sections that argue can drift apart. This skill closes that gap.

---

## Origin

This skill was identified through a field test failure. A document produced with Skills 1–5 explicitly applied still contained narrative sentences that used stronger epistemic vocabulary than the document's own status classifications allowed. The pattern:

- **Guardrail table declared:** `supported-by-analogy`
- **Narrative text said:** "reproduces the historical pattern of"

The five prior skills did not catch this because each operates on a specific reasoning stage, not on cross-document consistency. This is a structural blind spot in sequential guardrail architectures: intra-section auditing does not guarantee inter-section coherence.

---

## Constitutional rules

> **Rule 1:** Never accept a document as epistemically consistent if its narrative text makes claims at a higher epistemic status than its own classification sections declare for those same claims.

> **Rule 2:** The classification sections are the document's explicit epistemic contract. Narrative text that violates that contract is not a stylistic choice — it is a methodological inconsistency that misleads readers regardless of the author's intent.

Rule 1 defines the error. Rule 2 defines why it matters: a reader who reads only the narrative — which most readers do — receives claims inflated beyond what the methodology supports. The inflation is real even when the methodology section correctly classifies the same claim.

---

## The failure mode this skill targets

Sequential guardrail application creates a structural gap:

```
Guardrail section → correctly classifies claim as supported-by-analogy
         ↓
(Several paragraphs of analysis)
         ↓
Narrative section → uses "reproduces", "proves", "demonstrates conclusively"
         ↓
No individual prior skill catches this — each audits its own stage
```

This gap is not a failure of any individual skill. It is a failure of the architecture when skills are applied sequentially without a final consistency pass. Skill 6 is that pass.

The gap is especially likely to appear when:
- The document was produced in multiple sessions or drafts
- The guardrail sections were written first and the narrative was written or revised afterward
- The author correctly calibrates the methodology section but lets the argument "run hot" in the prose
- AI-assisted writing is involved: the model may correctly label a status when prompted, but use inflated vocabulary when generating narrative flow

---

## Official consistency vocabulary

Every detected inconsistency receives one of these labels:

| Label | Meaning |
|-------|---------|
| `inflation` | Narrative text uses vocabulary implying a higher status than the classification section declares for the same claim |
| `deflation` | Narrative text hedges a claim more than the classification section warrants — less common, but misleads in the opposite direction |
| `scope-expansion` | Narrative text applies a classified claim to a broader domain, population, or time period than the classification section scoped it to |
| `identity-from-analogy` | Narrative text uses identity vocabulary ("is", "reproduces", "equals") for a relationship the classification section labeled as analogical |
| `universal-from-conditional` | Narrative text uses universal quantifiers ("all", "any", "every") for a claim the classification section conditioned or scoped |
| `causal-from-correlational` | Narrative text implies causal direction for a relationship the classification section labeled as associational or correlational |
| `consistent` | No inconsistency detected for this claim |

Multi-label is allowed when a single inconsistency involves more than one type. Never invent hybrid labels.

---

## Workflow

### STEP 0 — Identify the document's epistemic contract

Before auditing consistency, extract the document's own explicit classifications. These may appear as:

- Status tables (e.g., "Epistemic Status" columns)
- Guardrail output sections (produced by Skills 1–4)
- Methodology sections that explicitly classify claims
- Any section where the document explicitly declares what it does and does not claim

For each classified claim, record:

```
CLAIM: [exact statement as classified]
DECLARED STATUS: [label from the classification section]
DECLARED SCOPE: [domain, population, conditions as stated]
LOCATION: [section/table where this classification appears]
```

If no explicit classifications exist in the document → this skill does not apply. Use Skill 4 instead.

---

### STEP 1 — Extract narrative claims about the same subject matter

Scan the narrative text for every statement that concerns a claim covered by the document's classification sections.

For each narrative statement, record:

```
NARRATIVE CLAIM: [exact statement as it appears in the text]
IMPLIED STATUS: [what epistemic status does this vocabulary imply?]
IMPLIED SCOPE: [what domain or population does the text apply this to?]
LOCATION: [section/paragraph where this appears]
MATCHES CLASSIFIED CLAIM: [which entry from STEP 0?]
```

**Vocabulary audit — inflation signals to watch for:**

| Word or phrase | Implied status | Common declared status it inflates |
|---------------|---------------|------------------------------------|
| "proves", "demonstrates", "shows conclusively" | `proven` | Often `empirically-supported` or `supported-by-analogy` |
| "reproduces", "is identical to", "is the same as" | identity | Often `supported-by-analogy` or `transferable_with_caveats` |
| "always", "never", "in all cases", "any" | universal | Often `empirically-supported` (scoped) or `verified-computationally` (bounded) |
| "causes", "leads to", "results in" | causal | Often `empirically-supported` (associational) |
| "confirms", "validates", "establishes" | `proven` or `empirically-replicated` | Often `supported-by-heuristic` |
| "the pattern repeats", "history shows" | established historical fact | Often `supported-by-analogy` |
| "clearly", "obviously", "evidently" | certainty | Often `plausible-unverified` or `widely-believed` |

**Vocabulary audit — deflation signals:**

| Word or phrase | Implied status | May deflate |
|---------------|---------------|------------|
| "might possibly suggest" | `conjectured` | Sometimes `empirically-replicated` |
| "there is some evidence that" | `conjectured` | Sometimes `empirically-supported` |

---

### STEP 2 — Compare and classify inconsistencies

For each pair (classified claim, narrative statement), assess:

1. Does the narrative vocabulary imply a status higher than the declared status?
2. Does the narrative scope extend beyond the declared scope?
3. Does the narrative imply a relationship type (causal, identity, universal) that the classification section did not support?

Classify each inconsistency using the official vocabulary above.

**The comparison is directional:** the classification section is the reference. The narrative section is what is being audited against it. If they conflict, the classification section wins — it represents the deliberate methodological judgment.

---

### STEP 3 — Assess severity

Not all inconsistencies are equally consequential. For each detected inconsistency, assess:

| Severity | Criterion |
|----------|-----------|
| `critical` | The inconsistency concerns a claim that is load-bearing for the document's main conclusion, AND the vocabulary inflation would lead a reader to believe the conclusion is more strongly supported than it is |
| `significant` | The inconsistency concerns a claim that is relevant but not the main load-bearing claim, OR the inflation is substantial but the conclusion would still follow at the correct status |
| `minor` | The inconsistency concerns a peripheral claim or involves a small vocabulary mismatch that does not change how a reader evaluates the argument |

---

### STEP 4 — Produce the Consistency Report

```
DOCUMENT SECTION AUDITED: [title or identifier]

EPISTEMIC CONTRACT (from classification sections):
- Claim 1: [statement] → [declared status] ([scope])
- Claim 2: [statement] → [declared status] ([scope])
[...]

INCONSISTENCIES DETECTED:
┌─────────────────────────────────────────────────────────────┐
│ INCONSISTENCY #N                                            │
│ Type: [label from official vocabulary]                      │
│ Severity: [critical / significant / minor]                  │
│                                                             │
│ Classified as: [declared status + scope]                    │
│ Narrative says: "[exact quote]" → implies [inflated status] │
│                                                             │
│ Corrected formulation: [replacement text]                   │
└─────────────────────────────────────────────────────────────┘
[Repeat for each inconsistency]

CONSISTENT CLAIMS:
- [claim]: narrative vocabulary matches declared status ✓
[...]

SUMMARY:
- Total claims audited: N
- Consistent: N
- Inconsistencies: N (critical: N, significant: N, minor: N)
- Overall assessment: [consistent / inconsistent — requires revision]
```

---

### STEP 5 — Produce corrected formulations

For each inconsistency, produce a specific corrected formulation — not a general instruction to "use weaker language," but the exact replacement text calibrated to the declared status.

**Calibration guide:**

| Declared status | Replace identity/causal/universal with |
|----------------|----------------------------------------|
| `supported-by-analogy` | "presents structural similarities to", "exhibits analogous patterns to", "shares institutional mechanisms with" |
| `empirically-supported` | "the evidence is consistent with", "data from [scope] indicate", "within the studied [population/domain]" |
| `supported-by-heuristic` | "plausibility arguments suggest", "the pattern is consistent with the expectation that" |
| `widely-believed` | "is generally held in the field to", "most researchers accept that" |
| `plausible-unverified` | "it is plausible that", "this has not been verified but is consistent with" |

For `scope-expansion`, reduce the scope explicitly: "in the [studied] cases" rather than "in all cases."
For `universal-from-conditional`, restore the condition: "when [condition holds]" rather than "always."
For `identity-from-analogy`, replace identity verbs with relational verbs: "exhibits isomorphism with" rather than "is identical to" or "reproduces."

---

## Application to the field test case

The failure that motivated this skill:

**Classified in the status table:** "O padrão decisório de datacenters reproduz o das hidrelétricas" → declared status: `supported-by-analogy`

**The problem:** The phrase itself — which appeared both in the table and in narrative text — uses the verb *reproduzir* (to reproduce), which implies identity or derivation. This is a `identity-from-analogy` inconsistency: the declared status is analogy, but the vocabulary implies identity.

**Corrected formulation:** "O padrão decisório de datacenters apresenta isomorfismo estrutural com o das hidrelétricas" ("presents structural isomorphism with") — preserves the analogy insight, removes the identity claim.

**Why Skills 1–5 did not catch this:** The claim appeared in the classification table as the thing being classified. Each prior skill audited the claim in the context of its own stage (evidence comparison, method transfer, chain integrity, status boundary). None was positioned to compare the table label against the table content for internal consistency, or to compare the table against later narrative uses of the same formulation.

---

## When this skill is most necessary

Skill 6 is especially valuable when:

1. **Multi-session documents:** the methodology was written in one session and the argument in another — vocabulary drift is likely
2. **AI-assisted writing:** models correctly label status when prompted to classify, but use more confident vocabulary when generating narrative flow
3. **Interdisciplinary research:** borrowed vocabulary from a source discipline may carry epistemic implications the author did not intend
4. **Pre-submission review:** final gate before the document goes to reviewers who will hold the author to what the narrative says, not what the methodology section qualifies
5. **Documents with explicit methodology sections:** the more deliberate the methodology, the more important it is that the narrative honors it

---

## Relationship to other skills in the family

```
Skill 5 — question-frame-audit         → Is the question well-framed?            [before everything]
Skill 1 — evidence-commensurability    → Are the evidence sources comparable?     [before synthesis]
Skill 2 — cross-discipline-bridge      → Is the methodological transfer valid?    [before import]
Skill 3 — proof-chain-integrity        → Is the reasoning chain intact?           [during inference]
Skill 4 — heuristic-proof-boundary    → What is the epistemic status of support? [before concluding]
Skill 6 (this skill) — cross-section-consistency → Is the text consistent with its own classifications? [after all of the above]
```

Skills 1–5 audit specific reasoning stages. Skill 6 audits the document as a whole — specifically, the relationship between what the document declares about its claims and what the document says about them in prose.

**Dependency:** Skill 6 requires that the document have been processed by at least Skill 4 (heuristic-proof-boundary), since the epistemic contract it audits against must exist. Applying Skill 6 to a document without explicit epistemic classifications produces no output — use Skill 4 instead, which generates those classifications.

**Sequence:** Apply Skill 6 last, after all five prior skills. It is not a replacement for any of them — it catches a class of error that none of them is positioned to catch.

---

## Key heuristics

- **The classification section is the standard; the narrative is what gets audited.** Not the reverse.
- **Vocabulary inflation is a real error even when the underlying judgment is correct.** A claim correctly classified as `supported-by-analogy` that is described in narrative text as "reproducing" a pattern produces a false impression for readers, regardless of the author's intent.
- **Small words carry large epistemic weight.** "Reproduces" vs. "resembles." "Proves" vs. "is consistent with." "Any" vs. "in studied cases." These are not stylistic choices — they are epistemic commitments.
- **The most dangerous inconsistencies are in the document's main claim.** Check the conclusion and its direct supporting claims first.
- **AI-generated text is systematically prone to this failure mode.** Models optimize for narrative flow and may use confident vocabulary even when the same model, prompted to classify, would correctly assign a lower epistemic status. This skill is therefore especially important for AI-assisted research documents.
