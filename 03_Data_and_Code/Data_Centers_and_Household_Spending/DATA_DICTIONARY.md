# Data Dictionary

## Frozen Inputs

| File | Unit | Contents |
| --- | --- | --- |
| `Affinity - City - Monthly.csv` | City area × month | Provider spending indexes and provisional flag; 4,108 rows across 52 observed areas |
| `GeoIDs - City.csv` | City metadata record | Names, states, representative coordinates, and 2019 population; 53 records |
| `GeoIDs - County.csv` | County | FIPS identifiers and the city-to-county crosswalk; 3,142 records |

`year` and `month` identify the calendar month. `day_endofmonth` is retained in the source. `cityid` is an Opportunity Insights identifier. `freq=m` identifies the monthly release. `provisional=1` marks provisional rows, which the analysis excludes. A dot in an original CSV is missing, never zero.

Memphis, city ID 20, maps to Shelby County, Tennessee, FIPS 47157. The data describe spending by cardholders residing in the geography, including their purchases elsewhere. They do not describe only purchases at Memphis merchants. Indianapolis is in the metadata but has no observations in this spending snapshot. Nashville is excluded from comparison fitting because it shares TVA wholesale exposure. Fifty complete comparison areas remain.

## Spending Variables

| Source Column | Interpretation | Role |
| --- | --- | --- |
| `spend_aer` | Arts, entertainment, and recreation | Primary outcome |
| `spend_aap` | Apparel and accessories | Complementary discretionary outcome |
| `spend_acf` | Accommodation and food services | Complementary discretionary outcome |
| `spend_retail_no_grocery` | Retail excluding grocery | Broader comparison |
| `spend_all` | Total card spending | Broader comparison |
| `spend_grf` | Grocery spending | Budget comparison, not an unaffected outcome |

Values are fractional changes from the provider's January 6–February 2, 2020 reference period, with seasonal adjustment. An input of 0.20 denotes an index 20% above that reference. The program computes `100*log(1+x)` and analyzes changes in that log index. It uses the `spend_` columns; similarly named `spend_s_` columns do not supply the same seasonal treatment. The index contains no household-level dollar denominator. Category shares and individual income are unobserved in these files.

The provider's underlying high-frequency release changes from daily to weekly observations in June 2022. The study consistently uses the publisher's monthly files. The final available month is June 2026; July 2026 is provisional. The common analysis frame ends in May 2026 so that all three specified twelve-month windows are complete.

## Released Results

`gap_log_points` is the post-period mean of the target-minus-comparison log-index gap, less its January 2022–February 2024 mean. `relative_gap_pct = 100*(exp(gap_log_points/100)-1)`. This is a ratio-of-geometric-means comparison, not an arithmetic percentage-point change, a cash total, or a causal estimate.

`observed_change_log_points` and `comparison_change_log_points` retain both components. `method` records equal weights, five matched areas, or the fixed-penalty synthetic comparison. `start`, `end`, and `months` define the post-period. `rank` orders the 54 discretionary estimates from most negative to most positive.

`conditional_low` and `conditional_high` are percentiles of circular moving-block resampled monthly gaps, holding the baseline and fitted weights fixed. They describe time-series stability conditional on the constructed comparison. They are not causal confidence limits. `holdout_rmse` is the root mean squared prediction discrepancy in six pre-arrival months omitted during fitting. Placebo rows identify the comparison area treated as a target; these areas are not assumed unexposed to all data-center growth.
