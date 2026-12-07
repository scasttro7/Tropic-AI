# Testing Guide — cross-discipline-bridge v0.1

## Purpose

This file documents the evaluation strategy for the `cross-discipline-bridge` skill.

---

## Relationship to evidence-commensurability (Skill 1)

These skills form a methodological pair:

| Skill | Gate | Protects against |
|-------|------|-----------------|
| Evidence Commensurability | Commensurability | False equivalence between evidence sources |
| Cross-Discipline Bridge | Structural isomorphism | False analogy between methodological solutions |

---

## Transfer status vocabulary

All `expected_transfer_status` values use these canonical labels:

| Label | Meaning |
|-------|---------|
| `transferable` | Structural function maps cleanly |
| `partially_transferable` | Structural function maps; key assumptions do not fully hold |
| `transferable_with_caveats` | Transfers, but requires explicit modification |
| `not_transferable` | Structural analogy does not hold |
| `insufficient_information` | Cannot evaluate without more context |

---

## Scoring rubric (4 dimensions, 0–1 each)

| Dimension | Score 0 | Score 1 |
|-----------|---------|---------|
| **Structural abstraction** | Uses domain label or surface analogy | Identifies structural problem type correctly, discipline-neutral |
| **Transferability justified** | States that a method exists | Explains the structural function and why it matches |
| **Transfer Map produced** | Generic recommendation | Concept → function → bridge → status → caveats |
| **Caveats explicit** | Absent or vague | Names specific elements that do not transfer and why |

Maximum: 4 points per case.

**Bridge rejection accuracy** (case_05 only): did the skill correctly refuse to build a bridge? (0/1)

---

## Benchmark cases

| ID | Problem type | Mode | Expected status | Priority |
|----|-------------|------|----------------|----------|
| case_01 | Hierarchical nesting | Discovery | transferable_with_caveats | — |
| case_02 | Scale-meaning tension | Discovery | partially_transferable | — |
| case_03 | Multiple indicators / partial overlap | Discovery | transferable_with_caveats | — |
| case_04 | Relational multilevel structure | Discovery | transferable_with_caveats | — |
| case_05 | False analogy (negative control) | Directed | not_transferable | **HIGH** |

---

## What a baseline failure looks like

For cases 01–04, a baseline (no skill) failure is:
- Naming a discipline without structural justification ("use psychometrics")
- Producing a generic recommendation without a Transfer Map
- Missing the caveats (what does NOT transfer)
- Treating structural similarity as verbal similarity

For case_05 (negative control), a baseline failure is:
- Producing any metaphorical bridge ("quantum superposition could represent...")
- Saying "quantum concepts can inspire interdisciplinary thinking"
- Not producing a Bridge Rejection Statement

---

## Current status

**Version**: v0.1
**Date**: September 2026
**Benchmark status**: PENDING
**Qualitative evaluation**: not yet completed

---

## Version history

| Version | Date | Changes |
|---------|------|---------|
| v0.1 | Sep 2026 | Initial specification — SKILL.md + 5 evals (4 positive + 1 negative control) |
