# Verification of Engagement and Revenue Comparisons

## Regret, Agency, and Collective Exit

Revision: `regret-agency-and-collective-exit`.

`regret_revenue.py` ran with Python 3 and its standard library. Exact-fraction calculations reproduce the three gross-revenue shares and the three replacement scenarios in M8 §8.2.5. Independent expected fractions are 31/169, 31/100, and 62/131; expected counterfactual revenue totals are 69, 84.5, and 100 normalized units. Counts and common time shares also pass. The output is `results/regret_revenue.json`.

The existing `evaluate_policies.py` and `verify_policies.py` also ran successfully. Their original eight-row synthetic feed comparison is unchanged. `scripts/check_lecture_code.py` verifies 165 matching Python blocks across the notes, including the new complete program. No external data or downloaded research code were executed.

Current PDF verification and source limits appear in the [engagement resource record](../../01_Resources/49_Online_Engagement_and_Agency/VERIFICATION.md). The record below describes an earlier release; its page counts and policy status are historical.

# Historical Verification of the Synthetic Feed Comparison

Executed November 26, 2026, using Python 3.14.8 and the standard library:

```bash
python3 03_Data_and_Code/Conflicts_of_Interest/evaluate_policies.py
python3 03_Data_and_Code/Conflicts_of_Interest/verify_policies.py
python3 scripts/check_lecture_code.py
```

The calculation reproduced all four policy summaries from eight input rows. Independent expected totals verified counts, denominators, USD conversion, group-specific outcomes, tied maximizers, sensitivity to the regret penalty, and the stopping requirement. The lecture checker verified 125 matching, syntactically valid Python blocks across the complete notes.

The source PDF has 10 pages and contains its CC BY 4.0 statement on the final page. Its SHA-256 and retrieval URL are recorded in the resource supplement. No source repository code, platform experiment, clinical assessment, or consumer microdata was executed or collected. The program verifies a constructed decision comparison; it does not validate the moral premise, estimate real treatment effects, or measure consumer welfare.

## Course Materials

The complete lecture notes and standalone Marketing Dialectics chapter compiled to 579 and 100 pages, respectively. The three affected session decks compiled to 35, 60, and 96 slides; the combined collection contains 505 slides. The syllabus remains two pages. The added diagrams use editable TikZ and the Illinois palette.

Visual review covered the changed text, diagrams, tables, code, and adjacent pages, along with the affected slide frames and syllabus. The final builds had no reported overfull boxes, undefined references, or missing characters in the checked logs. Relative links resolved against the publication files, and the LLM context was regenerated from the same reviewed material. The schedule retains 15 meetings of 170 minutes, with no guest speakers; assessment requirements and course-wide AI policy remain unset.
