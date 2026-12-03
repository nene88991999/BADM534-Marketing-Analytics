# Data Dictionary

## Published Estimates

`reported_estimates.csv` contains one row per printed coefficient or separately reported linear combination. `id` is the unique course identifier. `table`, `page`, and `column` locate the source; pages are PDF pages, matching the main paper's printed pages. `column=prose` identifies the two all-high combinations on p. 28. `estimate` and `se` preserve the printed precision. `clusters` and `observations` are the reported utility and utility-quarter counts. `fixed_effects=yes` means utility and quarter-of-year effects in the source specification. It does not imply calendar-quarter effects.

| Field or Value | Definition and Units |
|:---|:---|
| `industrial_price` | Average industrial revenue per MWh, dollars/MWh |
| `residential_price` | Average residential revenue per MWh, dollars/MWh |
| `cost_per_mwh` | Total utility cost per MWh, dollars/MWh |
| `sales_mwh` | Total utility quarterly electricity sales, MWh |
| `MW` | Added capacity in MW; coefficient units are outcome units per MW |
| `percentage_point` | 100 times cumulative added MW divided by pre-anchor peak MW; coefficient units are outcome units per percentage point |
| `capacity` | Cumulative additions using the 2020–2025 anchor window |
| `capacity_2022` | Cumulative additions using the 2022–2025 anchor window |
| `cloud` | Developer is Google, Amazon, Meta, or Microsoft |
| `other` | All developers outside the four-company category |
| `baseline` | Slope for the omitted indicator group or joint omitted groups |
| `high_utilization`, `high_outage`, `high_experience` | Capacity-by-indicator interaction increment; not the group's total slope |
| `all_high` | Reported sum of baseline and three operating-characteristic interactions |

## Published Donor Diagnostics

`donor_diagnostics.csv` has one row per outcome and treated utility. `utility` preserves the source name. `pre_rmspe` is the root mean squared pre-treatment price-prediction error in dollars/MWh across 16 quarters. `normalized_rmspe` is transcribed as printed; the table does not define its normalization denominator, so no additional interpretation is assigned. `positive_donors` counts weights strictly above zero. `largest_weight` is a dimensionless share rounded to three decimals. `pdf_page` and `table` locate the original row. Donor identities are not inferred from treated utility names.

## Calculated Outputs

- `precision.csv`: input fields plus standard-normal p-value, individual 95% interval, one-sided 95% upper bound, MDEs, and a separate t reference with degrees of freedom equal to clusters minus one. Exact source p-values are not recovered from rounded coefficients.
- `detection_power.csv`: hypothetical true residential price increments at the paper's fixed reference exposure and zero-test power at 5% and 10%.
- `harm_exclusion.csv`: positive margin, hypothetical true effect, power to exclude that margin, TOST power, precision needed for 80% exclusion power, information ratio, and observed one-sided p-value. Required precision is blank when the target effect is at or above the margin.
- `selection.csv`: conditional wrong-sign probability, expected magnitude ratio, and mean positive significant estimate under each explicit hypothetical effect and test level.
- `contrast_sensitivity.csv`: differences, scenario correlations, and implied contrast SEs, intervals, p-values, and MDEs. Correlations are not estimated.
- `developer_contrast_reconstruction.csv`: approximate SE and covariance correlation obtained by conditionally inverting the reported p=0.101 under two alternative reference distributions. The CSV labels the reference assumption explicitly.
- `common_exposure_scenarios.csv`: subgroup predictions at hypothetical common doses of 1, 5, and 10 exposure points. These are not observed subgroup averages.
- `multiplicity_sensitivity.csv`: Bonferroni calculations for three stated candidate families. No analysis plan or independence assumption is reconstructed.
- `se_sensitivity.csv`: scenario multipliers on the reported SE, with their effect on detection, MDE, and upper bounds. Both smaller and larger SEs are considered.
- `bias_sensitivity.csv`: externally imposed absolute bias bounds, corrected upper bounds, least-favorable assurance power, and zero-test rejection under a biased estimator with causal effect zero. The least-favorable bias for coverage differs from that for assurance power.
- `sales_scenarios.csv`: hypothetical full-quarter net utility load at 2,190 hours per quarter and the stated utilization. Timing, utility matching, and unchanged other load are conditions of the comparison.
- `donor_bounds.csv`: source diagnostics plus bounds on the sum of squared weights and its inverse. Bounds use printed weights as exact; inverse concentration does not count independent regression clusters.
- `rounding_sensitivity.csv`: extrema of p-values allowed by half-unit rounding intervals for two selected cells. These are sensitivity ranges, not confidence intervals.
- `summary.json`: reference exposure, scaled estimate and uncertainty, fixed-denominator growth shares, donor summaries, and exact synthetic fixed-effects checks.

All probabilities use a fixed normal sampling model unless a field explicitly identifies the t critical-value sensitivity. Intervals are individual and omit sampling uncertainty in the illustrative exposure and growth denominator. None is a posterior interval or a household-level harm estimate.
