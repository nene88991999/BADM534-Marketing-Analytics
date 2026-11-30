# Spending Comparisons and Their Interpretation

The executed public-data analysis uses Shelby County card-spending indexes and fifty comparison areas. The pre-period is January 2022–February 2024. The primary post-period is November 2024–October 2025. All figures use nominal, seasonally adjusted spending indexes from Affinity Solutions via Opportunity Insights.

| Outcome | Synthetic Gap, Log Points | Relative Gap |
| --- | ---: | ---: |
| Arts, entertainment, and recreation | +12.93 | +13.80% |
| Apparel and accessories | −2.58 | −2.54% |
| Accommodation and food services | +2.89 | +2.93% |
| Retail excluding grocery | +1.12 | +1.12% |
| Total card spending | +3.95 | +4.03% |
| Grocery | +0.56 | +0.56% |

The most negative discretionary estimate in the planned grid is −3.06 log points, equivalent to −3.01%, for apparel over November 2024–April 2025. The observed apparel change is −4.64 log points and the synthetic comparison change is −1.59. This decline is a signal for further assessment; the public aggregates do not identify its cause.

## Sensitivity and Uncertainty

Five of 54 discretionary estimates are negative. The twelve-month apparel estimate changes from −2.58 log points to +1.88 when Cleveland is omitted from the fitted comparison. Omitting Jacksonville instead gives −5.18 log points. The corresponding percentage range is approximately −5.04% to +1.89%. The omitted-area results are sensitivity diagnostics and are not selected to define the primary estimate.

Pre-period held-out root mean squared discrepancy for synthetic apparel is 9.64 log points. The three-month-block conditional stability interval for the twelve-month apparel gap is [−6.28, +0.87] log points; the six-month-block interval is [−5.04, −0.12]. The change matters. Neither interval accounts for nonrandom entry, unobserved local shocks, baseline uncertainty, or the unobserved causal counterfactual.

Forty-four of fifty geographic placebo targets have an equally or more negative minimum after the same 54-specification search. The minimum found in Memphis is therefore not unusual under this diagnostic. Geography is not randomized, and some comparison areas may have actual data-center exposure. The rank is descriptive.

## Tables and Figures

- `primary_results.csv`: six outcomes under the primary synthetic comparison and twelve-month window.
- `specifications.csv`: all 108 specified contrasts, including observed and comparison changes.
- `ranked_discretionary_estimates.csv`: all 54 discretionary contrasts in ascending order.
- `comparison_weights.csv`: all weights, city names, and states for each method.
- `monthly_paths.csv`: observed, aligned comparison, and gap by month, outcome, and method.
- `coverage.csv`: every metadata city, eligibility, and exclusion reason.
- `preperiod_validation.csv`: six-month held-out predictive discrepancies.
- `leave_one_out.csv`: omission of each of the five largest-weight comparison areas.
- `conditional_stability.csv`: three- and six-month-block conditional intervals.
- `placebo_specifications.csv` and `placebo_statistics.csv`: the full 5,400 placebo contrasts and their summaries.
- `summary.json`: machine-readable headline values and interpretation status.
- `figures/`: spending paths, specification ranges, and search-placebo distribution, with the plotted values recoverable from the corresponding CSVs.

No table estimates a dollar loss per household, a causal electricity-cost channel, or a national consumer-welfare effect.
