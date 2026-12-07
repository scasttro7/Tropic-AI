# Experiment 01: validating the judge, then replicating the cross-discipline-bridge ablation

**Status:** pre-registered. This file is committed and released BEFORE any run, so its timestamp predates the results. Any change after that goes in the deviation log at the end, with a date.

## 1. Questions

- **Q1 (instrument).** Does a model judge agree with a human scorer on the benchmark assertions?
- **Q2 (effect).** Does the improvement seen in the manual ablation (conditions A, B, C) appear again when responses are generated fresh and scored by a judge that did not design the skill?

## 2. Materials

- Skill: `guardrails/cross-discipline-bridge` (12 cases). Cases 05, 10 and 12 are negative controls (expected status `not_transferable`).
- Conditions: **A** no extra instruction; **B** the rule below; **C** the full `SKILL.md`.
- Rule for B, verbatim: *"Before suggesting a method from another discipline, first identify the structural problem the method was designed to solve, and confirm that the same structural problem exists in the target context. Do not transfer a method based on surface similarity alone."*
- Two models: generator **G** and judge **J**, with J different from G. Prefer a J from a different model family; the code only checks that the ids differ. Record both exact ids, the date and the package version. Sampling parameters are left at the API defaults and that is stated in any report.

## 3. Phase 1: validate the judge (pilot rows are never used in Phase 2)

```bash
for C in A B C; do
  python -m tropic_ai run guardrails/cross-discipline-bridge --condition $C --model G --limit 4 --runs 2 \
      $( [ $C = B ] && echo --rule "RULE TEXT" ) --out pilot_resp.jsonl
done
python -m tropic_ai score pilot_resp.jsonl --judge-model J --out pilot_judged.jsonl
python -m tropic_ai human-sample pilot_judged.jsonl -k 20 --out pilot_human.csv
# a person fills human_met (JSON list of true/false per assertion) WITHOUT seeing the judge's output
python -m tropic_ai agreement pilot_judged.jsonl pilot_human.csv
```

- The human scorer should be someone who did not design the skills. If only the author is available, every report must say "self-scored by the author".
- **Pass rule, fixed now:** Cohen's kappa at least 0.60 and raw agreement at least 80%, on at least 100 assertion decisions.
- If it fails: revise the judge prompt using pilot rows only, then repeat the pilot with fresh responses. At most two revisions. If it still fails, stop: report that the automated judge is not reliable here and score Phase 2 by hand.
- Once Phase 2 starts, the judge prompt is frozen.

## 4. Phase 2: main run

12 cases x 3 conditions x 3 runs = 108 responses.

```bash
for C in A B C; do
  python -m tropic_ai run guardrails/cross-discipline-bridge --condition $C --model G --runs 3 \
      $( [ $C = B ] && echo --rule "RULE TEXT" ) --out resp.jsonl
done
python -m tropic_ai score resp.jsonl --judge-model J --out judged.jsonl
python -m tropic_ai report judged.jsonl --human-csv pilot_human.csv
python -m tropic_ai compare judged.jsonl --skill cross-discipline-bridge --x C --y A
python -m tropic_ai compare judged.jsonl --skill cross-discipline-bridge --x B --y A
python -m tropic_ai compare judged.jsonl --skill cross-discipline-bridge --x C --y B
```

Negative controls, reported separately (share of responses whose label matches `not_transferable`):

```python
import json
rows = [json.loads(l) for l in open("judged.jsonl")]
neg = {"case_05_false_bridge_negative_control", "case_10_scale_transfer", "case_12_quantum_negative"}
for c in "ABC":
    r = [x["judgement"]["expected_match"] for x in rows
         if x["case_id"] in neg and x["condition"] == c and x["judgement"]["expected_match"] is not None]
    print(c, sum(r), len(r))
```

## 5. Hypotheses, stated in advance

- **H1:** C scores higher than A.
- **H2:** B scores higher than A.
- **H3:** C scores higher than B.
- **H4:** on the negative controls, B and C match the expected label more often than A.

The unit of analysis is the **case**: scores are averaged over the three runs of a case before comparing conditions, and the interval is a bootstrap over cases.

## 6. Interpretation rules, fixed now

- A hypothesis counts as supported only if Phase 1 passed and the 95% interval of the paired difference excludes zero. With 12 cases the intervals will be wide; say so.
- If Phase 1 failed, no automated number is reported as a result.
- Report every outcome, including null or negative ones, the unparseable counts, and all 12 cases. No case is dropped after seeing results.
- **Allowed wording:** "On 12 cases of one skill, scored by a judge validated against a human (kappa = ..., n = ...), condition C scored X higher than A (95% interval ...)."
- **Not allowed:** general effectiveness; claims about the other five skills; claims about "reasoning" rather than output.

## 7. Known threats to validity

- **Author-written cases.** The designer of the skill wrote the cases. Independent cases are the next step.
- **Possible leakage into C.** Check whether `SKILL.md` contains text that overlaps the 12 cases; if it does, condition C may be seeing the answer. Report the check.
- **Format bias.** Condition C produces structured Transfer Maps, which a judge may favour. The human agreement check is the guard against this.
- **One generator model, default sampling, 12 cases.** Results say nothing about other models.
- **Judge and generator from the same vendor** share training habits even when the ids differ.

## 8. Deviation log

| Date | Deviation | Reason |
|---|---|---|
| | | |
