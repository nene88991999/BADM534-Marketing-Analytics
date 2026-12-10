# Verification of Auxiliary Data Examples

## Human Calibration and Assumptions about Bias, December 7, 2026

All three original analysis programs executed with Python 3.14.8. Ten checks passed: the six existing allocation and bias checks, plus four calibration checks covering the perfect-prediction boundary, invariance to a prediction mean shift, weak-prediction costs, and bias from selective human observations. The lecture-code check verified 164 matching, syntactically valid Python blocks. The source-arithmetic checks also passed.

```bash
python3 03_Data_and_Code/Auxiliary_Data/allocate_responses.py
python3 03_Data_and_Code/Auxiliary_Data/bias_sensitivity.py
python3 03_Data_and_Code/Auxiliary_Data/calibration_budget.py
python3 -m unittest discover -s 03_Data_and_Code/Auxiliary_Data -p 'test_*.py' -v
python3 scripts/check_lecture_code.py
python3 01_Resources/31_Auxiliary_Data_and_Bias_Geometry/source_checks.py
```

The separate calibration example calculates exact unconditional bias, variance, and MSE for an invented Gaussian population. At a common cost of 300, human-only MSE is 0.003333. With correlation 0.1, unit correction has MSE 0.007207 and pilot-weighted correction has MSE 0.003844. With correlation 0.8, these values fall to 0.002379 and 0.001899. The pilot-weighted construction charges 20 pilot pairs and integrates over its estimated slope. A 0.2 human-sample mean shift adds squared bias of 0.04 to human-only and corrected estimators. The tables report squared rating points. No confidence-interval coverage or empirical savings were evaluated.

The complete notes and standalone Marketing Dialectics notes compiled to 875 and 289 pages. The slide build and structural checks passed for fifteen 45-slide meetings with 170 minutes each. The ten unchanged session PDFs were retained, and the five updated decks were merged into the 675-page combined PDF. Every combined page matches the corresponding individual-deck text. The 37 existing artworks and 165 slide TikZ sources were preserved.

Visual review covered complete-notes PDF pages 151–153, 207–209, 336–338, 505–512, and 624–626; standalone Dialectics PDF pages 38–40; and the changed slide in each of Sessions 4, 5, 9, 11, and 14. The slide pages are 30, 31, 29, 42, and 11 respectively. Original and updated slide renders were compared. The reviewed equations, tables, code, figures, and nearby page breaks fit their layouts without observed clipping. Build logs report no overfull boxes. Existing underfull-box and package warnings remain.

The related-reading guide records the source sections inspected, including sources available only through their abstracts. The mathematical guarantees, evidence for bias restrictions, original teaching calculations, and philosophical applications are distinguished. No external model was called, no downloaded author code was executed, and no human dataset or published empirical result was replicated. The optional lab creates no new graded requirement. The manifest records the current inputs, programs, outputs, and documentation.

## Initial Verification, November 23, 2026

The following record describes the initial release and its document sizes at that date.

Verified November 23, 2026 with Python 3.14.8. Both original analysis programs use the standard library and calculate analytic moments from invented parameters. No human responses were collected, no model service was called, and no author code or empirical study was reproduced.

### Execution and Numerical Checks

From the repository root:

```bash
python3 03_Data_and_Code/Auxiliary_Data/allocate_responses.py
python3 03_Data_and_Code/Auxiliary_Data/bias_sensitivity.py
python3 -m unittest discover -s 03_Data_and_Code/Auxiliary_Data -p 'test_*.py' -v
python3 03_Data_and_Code/Auxiliary_Data/build_figures.py
python3 scripts/check_lecture_code.py
```

All six checks in `test_examples.py` passed. They cover the two profile contrasts; the closed-form allocation against an independent feasible grid; rounded counts and covariance from independently constructed joint regression normal equations; expected coefficient error and MSE under omitted feature bias; proportional sample growth and the expanded bias dictionary; and source-variance units and the no-auxiliary boundary. The covariance calculation reconstructs the five-parameter joint model rather than copying its scalar variance formula. The expanded dictionary uses a separate six-parameter model.

At total coefficient MSE 0.01, primary-only sampling requires 300 responses. The rounded mixed design uses 216 primary and 1,296 auxiliary responses, costs 228.96 normalized budget units, and has MSE 0.009920635. Its saving is 23.68%; the continuous allocation implies 24.285835%. An omitted auxiliary feature coefficient of 0.3 raises the expected feature estimate from 0.4 to 0.657142857 and total MSE to 0.076043084. Multiplying both sample counts by 32 reduces the variance to 0.000310020 while squared bias remains 0.066122449.

A temporary relocated copy ran both programs from `/tmp` with an explicit output directory. All five output files matched the saved analytic tables and summaries byte for byte. The general lecture-example verification passed. All 83 full Python blocks in the notes match their corresponding scripts and parse successfully.

### Figures and Documents

The plotted coordinates were independently compared with `profile_means.csv`, `value_curve.csv`, and `bias_sensitivity.csv`. All twelve series match the tables, zero-value comparison, stated limit, or one-third threshold to absolute tolerance 0.00000001. The two contrast panels share the same rating scale. The zero-cost endpoint is marked as a limit, and the sample-size chart separates variance, omitted-bias MSE, squared bias, and the original target.

The complete notes, Sessions 4, 5, 9, and 11, the combined slides, and the syllabus compiled. The thirteen affected note pages, all nine added slides, and both syllabus pages were visually inspected for equations, tables, labels, clipping, and code layout. The notes contain 369 pages and 97 TikZ figures. The fifteen decks contain 374 slides. All fifteen meetings retain contiguous 170-minute plans and the confirmed dates.

The examples describe a fixed linear model with known response and bias features and independent errors. Model correctness, respondent dependence, transport to new populations, and empirical cost savings require separate evidence. The optional lab provides practice with these distinctions and creates no graded requirement.

The [manifest](manifest.json) records the example inputs, programs, saved outputs, and figure hashes. The [source review](../../01_Resources/31_Auxiliary_Data_and_Bias_Geometry/SOURCE_REVIEW.md) separates the paper's retrospective calibrations from the original course calculations.
