# HBS Reassurance and Research Responsibility

Checked November 28, 2026. This review compares public wording with the unchanged 42-page paper and the course's previously verified reported-table calculations.

## Source Locations

The [HBS article](https://www.library.hbs.edu/working-knowledge/blaming-data-centers-for-higher-electric-bills-its-not-that-simple) was read directly (Kost, 2026). Relevant locations are its opening, the third findings bullet under the section about who pays, and its later discussion of possible future price changes. M8 §8.31 quotes two short clauses and preserves the article's positive overall finding and future qualification. The categorical subgroup assurance remains the object of criticism.

The [paper](RanaKapsNetessine_WorkingPaper2026.pdf) was checked at the abstract, page 3, Table 2 on page 23, and Table 4 and its accompanying interpretation on page 26 (Rana et al., 2026). A text search through the full source located the residual attribution on page 3 and the descriptive inflation adjustment in Appendix A.4. The course distinguishes the paper's own interpretations from wording authored by the HBS publication.

## Inverse Power and the Central Criticism

The central issue is whether weak findings support an economically meaningful conclusion of negligible harm. Inverse power supplies the relevant detection comparison (Andrews, 1989; M6 §6.34). Under the fixed Gaussian approximation, a true $2/MWh increase at the pooled reference exposure produces nonrejection in 52.8% of repeated samples. The four-developer slope used in the categorical HBS reassurance has separate detection thresholds: 0.314 for 50% power and 0.448 for 80% power, in dollars/MWh per exposure percentage point. Its realized one-sided 95% upper bound is 0.421 in the same units. Low sensitivity and an unresolved positive effect do not substantiate the public denial of a cost increase.

The pooled reference exposure is a ratio of reported means, not the four-developer group's observed mean. The calculations retain this distinction and the published utility-clustered standard errors. They establish the limited sensitivity of the fixed approximation to specified alternatives. They do not determine the true effect or identify low power as the sole cause of the realized result.

M6 §6.46.4 connects the argument to heterogeneity adjustment in pricing investigations. Controls may reduce precision or change the estimand; hierarchical pooling may lower subgroup detection under the selected posterior rule. Each mechanism needs separate support. The common reporting failure is using an unresolved harmful alternative as grounds for reassurance.

## Supported Findings

- The four-owner estimate is 0.158 with utility-clustered SE 0.160 in USD/MWh per capacity-exposure percentage point. The fixed-normal 95% interval is [-0.156, 0.472]; its one-sided 95% upper bound is 0.421. These are rounded displays of the previously verified calculations.
- The price comparisons retained in the notes leave the specified positive margins unresolved. They do not establish a categorical absence of an increase.
- The 4% share uses observed historical price growth as its denominator. It does not specify an acceptable household burden or identify household incidence.
- Subtracting that share gives a residual. The subtraction does not identify the named inflation, fuel, and grid-investment contributions asserted on page 3.

The paper contains positive overall findings and more qualified detection language for the subgroup. The criticism targets its unsupported interpretations and the public categorical cost denial. The existing inverse-power and reported-table calculations were reexecuted for this revision and matched their saved results. No utility-panel estimation was performed. The six price comparisons, three imposed bias scenarios, and their code remain unchanged.

## Normative Argument and Scope

M9 §9.83 makes the principle explicit: consequential assurances should be supported by reasons addressing the people exposed. A bounded, accurate statement is feasible. Under that principle, publishing unsupported categorical reassurance is ethically objectionable and warrants correction. The demonstrated inferential defect does not depend on proving a realized household loss.

Intentional deception, editorial control by a particular researcher, coordinated corporate dissemination, actual policy reliance, and a specific injury caused by the article are separate claims requiring additional evidence. The course makes no such finding. The [communication guide](PUBLIC_COMMUNICATION_AND_PUBLICATION.md) separates the documented errors, the normative premise, and the proposed correction.

## Course Integration

The primary discussion appears in M6 §§6.33–6.34, 6.46.4, M8 §8.31.1, and M9 §§9.26, 9.83. Sessions 9 and 14 and the optional communication exercise use the same distinction between weak detection and economic reassurance. The numerical programs and existing figure sources are unchanged.

## Earlier Build and Verification (November 27, 2026)

The revised full notes and standalone chapter compiled to 679 and 142 pages. Session 14 remains 130 slides and the combined deck remains 575 slides. All 135 Python listings match their source files. The calculation inputs and saved results are unchanged. Visual review covered 26 pages: full-notes pages 10, 13, 379–382, 534–536, and 678–679; standalone chapter pages 141–142; and Session 14 slides 53–55, 60–62, 68–70, and 127–130. No clipping or overlap appeared in the final renders. Artifact hashes are recorded in the [slide verification file](../../05_Slides/verification.json).

## Build and Verification (November 28, 2026)

The complete notes contain 739 pages and the standalone Marketing Dialectics volume contains 197. Sessions 9 and 14 contain 50 and 146 slides; the combined deck contains 598. All 137 Python listings match their source files. Nine regenerated tables match the saved values within relative and absolute tolerances of $10^{-11}$. The 20 existing logic, reported-table, and heterogeneity tests pass. Independent integration, elasticity, conditional-update, and calibration checks for the synthetic pooling example also pass.

Visual review covered 42 changed or adjacent PDF pages and the new diagram preview. The accounting identity and variable definitions appear together. No clipping or overlap appeared in the reviewed pages. The [verification record](../../05_Slides/verification.json) gives final artifact hashes, page selections, numerical scope, and the existing warning in an unchanged Session 14 figure. M9 §§9.83.1–9.83.4, the diagram, and two new Session 14 slides compare personal burdens with residual shareholder returns under explicit fixed-payment conditions.
