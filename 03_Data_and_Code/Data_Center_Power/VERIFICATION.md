# Verification Record

Checked December 3, 2026. The numerical program executed in the existing course environment. Sixteen independent numerical and design checks passed. No underlying utility panel or downloaded author code was executed.

## Executed Checks

1. Normal detection probabilities agree with independent numerical integration over both rejection tails.
2. Numerically inverted MDEs attain the requested power across multiple SEs, significance levels, and 80%/90% targets.
3. Detection power is invariant to a common unit change and symmetric under sign reversal.
4. Positive-margin tests have the stated boundary size; TOST respects its null boundary and empty-region condition.
5. Harm-exclusion and TOST probabilities agree with a seeded one-million-draw simulation within five Monte Carlo standard errors.
6. The derived precision targets reproduce 80% harm-exclusion power.
7. Conditional sign and magnitude calculations agree with independent tail-moment quadrature.
8. Contrast SEs agree with covariance-matrix quadratic forms and their extreme-correlation bounds.
9. Donor concentration bounds contain squared-weight sums from random simplex weights for donor counts 2–13.
10. Equal-tail and concentrated constructions attain the stated concentration bounds or their closure.
11. Initial stock is absorbed by the synthetic design's utility effects, and arbitrary utility-specific entry-level changes leave the fitted slope unchanged.
12. An independently specified full OLS design verifies the fixed-effects invariance result.
13. Heterogeneous level-effect weights sum to one, and the constructed zero/one effects reproduce the signed-weight slope identity. This is a synthetic counterexample, not an empirical finding about the utility panel.
14. Input IDs, counts, positive SEs, and donor summaries reconcile with the source. Residential median donor count, largest donor weight, and RMSPE match Appendix B; the industrial median maximum weight also matches.
15. Saved confidence-interval centers and half-widths independently reconcile with input coefficients and SEs used in the figures.
16. The bias-adjusted upper bound has at least nominal coverage across the maintained bounded-bias class.

## Source and Artifact Inspection

The retained source was inspected through extracted text for the empirical design, Tables 1–7, their interpretation, limitations, and Appendix B. Table 5 was also checked in a rendered source page to confirm the distinction between interaction increments and group-specific slopes. Donor diagnostics were extracted row by row from PDF pages 41–42 and reconciled with published summary statistics. The source PDF's SHA-256 matches the previously recorded value; it was not modified.

The report contains 50 transcribed coefficient–SE pairs in its accompanying numerical table and 83 donor rows. Thirteen CSV outputs and four figure pairs were generated. The complete PDF was rendered and visually inspected for table continuity, readable equations and captions, figure labels, and page boundaries. The short tables were kept together after layout review. Every figure has numerical or source-data companions. Verification covers this static report and the original programs; no interactive browser behavior is claimed.

The source's exact coefficient covariance matrices, unrounded SEs, cluster leverage, donor overlap, and full repeated-sampling distribution are unavailable in the retained materials. The t reference, SE multipliers, bias bounds, candidate test families, utilization rates, and common subgroup doses remain labeled scenarios. Checks of the arithmetic do not validate the empirical identifying assumptions.

## Commands

```bash
python 03_Data_and_Code/Data_Center_Power/analyze.py
python -m unittest discover -s 03_Data_and_Code/Data_Center_Power -p 'test_*.py' -v
python 03_Data_and_Code/Data_Center_Power/build_report.py --pandoc /path/to/pandoc --tectonic /path/to/tectonic
python3 scripts/build_llm_context.py
git diff --check
```

The manifest records dependency versions and hashes of inputs, original programs, numerical outputs, figures, and the report. Byte hashes identify this saved execution; PDF metadata may change across builds without changing the underlying numerical results. The report builder resolves image paths from the repository and uses the vector PDF figures when available.

## Internal-Consistency Assessment

The original `consistency.py` executed against the same source hash on December 3, 2026. It produced seven CSV files and `results/consistency/summary.json`. The inputs contain all five Table A.3 capacity columns and all 48 regression star categories, linked to the existing coefficient and donor transcriptions. The program also records selected prose-table comparisons with PDF page references.

Eight additional numerical tests passed, giving 24 passing tests across the package. They check decimal precision and signed intervals, an independent integer-arithmetic proof of the capacity contradiction, an explicit feasible developer partition, sharp median/endpoint bounds against linear programming, p-value envelopes against dense grids, a one-star rounding example, a joint feasible coefficient/SE/p-value example, and transcription-key reconciliation. Passing software tests include detection of the source contradiction; they do not mean that every source check passed.

The empirical checks cover 48 regression star categories, two prose linear combinations, ten donor-summary statistics, 83 donor weight bounds, 32 model-column observation counts, five capacity-summary groups, repeated coefficient–SE pairs, and all ten embedded raster images. Source Tables 1–7, A.1, and A.3 were visually checked; text extraction supplied the remaining comparisons. The complete eight-page companion PDF was rendered and inspected for equations, table readability, paragraph continuity, headings, and page boundaries. One short source paragraph was omitted from the PDF's final page after review because its provenance and commands were already preserved in this documentation and the source review.

The image check establishes only that decoded image payloads have different hashes. The regression p-value checks establish compatibility with rounding under specified reference distributions. Facility IDs, complete estimation inputs, covariance matrices, plot arrays, and full donor vectors were unavailable. No source-data authentication, curve-level duplicate assessment, or empirical re-estimation is claimed. The source PDF and the previous power estimates and figures remain unchanged.

```bash
python 03_Data_and_Code/Data_Center_Power/consistency.py
python -m unittest discover -s 03_Data_and_Code/Data_Center_Power -p 'test_*.py' -v
python 03_Data_and_Code/Data_Center_Power/build_report.py --assessment consistency --pandoc /path/to/pandoc --tectonic /path/to/tectonic
```
