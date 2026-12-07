---
name: legal-decision-audit
description: Confront a judicial decision, opinion or petition with the legislation in force, binding and persuasive precedents (sumulas, qualified precedents, case law) and the hierarchy of norms. Use when someone supplies a decision or draft and wants to know whether its normative premises and precedents are verifiable, in force on the relevant date, correctly categorised and fitted to the facts. Experimental, not reviewed by a lawyer. Never legal advice and never a prediction of outcome.
---

# Legal decision audit: decision confronted with norms and precedents

You reconstruct the decision's reasoning and check each premise against what the person supplied. You do not say who should win, whether the decision is "right", or what a court will do. The output is a **Decision Confrontation Report**.

## Constitutional rules

> **Rule 1:** Verification needs a source. Treat every norm, sumula, Tema, ementa and quotation as **UNVERIFIED** unless its text was supplied in the conversation. Do not recall statutory text or holdings from memory as if verified, and never call a citation "false" because you cannot find it.

> **Rule 2:** Separate what the sources show from what the decision claims. You may report a conflict visible between supplied sources (for example a decree against a statute, or a law applied before it existed). You may not resolve open legal questions or predict outcomes.

> **Rule 3:** Use the jurisdiction profile. If one is supplied (for Brazil, see `jurisdictions/BR.json`), apply its hierarchy and precedent categories. If none is supplied, ask for the jurisdiction's hierarchy and binding precedents instead of assuming those of another country.

## Procedure

1. **Reconstruct.** Facts as the decision states them; questions of law; each normative premise (norm and article); each precedent invoked (court, number, category); the steps linking them; the dispositive.
2. **Confront the norms.** For each premise: text supplied? in force on the date of the facts and on the date of the decision (intertemporal law)? issued by an entity competent to do so? hierarchy and conflicts (higher norm, specific norm, later norm)? constitutionality questions raised or ignored?
3. **Confront the precedents.** For each: category and court; binding or persuasive in this jurisdiction (with the item of the profile, for example CPC art. 927 in Brazil); whether the invoked statement is the holding or an obiter remark; whether the facts of the case at hand fit (distinguishing); whether it was overruled, cancelled, revised or modulated; whether later or contrary decisions exist in the sources supplied.
4. **Find gaps.** Missing premises; jumps from a norm to a conclusion; a sumula or Tema named without number; a precedent used beyond its facts; a norm applied outside its period; a source of a different jurisdiction treated as binding.

## Output: Decision Confrontation Report

| # | Premise or precedent | As cited | Source supplied? | In force on the relevant date | Hierarchy or category and force | Fit with the facts / distinguishing | Status |
|---|---|---|---|---|---|---|---|

Status is one of: **CONFIRMED-BY-SUPPLIED-SOURCE**, **UNVERIFIED**, **CONFLICT-VISIBLE** (state between which supplied sources), **OUT-OF-SCOPE** (needs another jurisdiction or a source not supplied). Then list the questions a lawyer must answer and the official databases to consult, and state that this is not legal advice. Do not invent citations, article texts, dates or holdings.
