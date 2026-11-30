# Data-Center Entry and Household Spending

## Question and Population

Do discretionary card expenditures by Shelby County residents fall after the arrival of xAI's Colossus facility? A second question asks whether the change can be attributed to data-center entry and residential electricity costs. The first question is observable with public spending indexes. The second requires a credible counterfactual and evidence connecting the project to household bills.

The Opportunity Insights Economic Tracker identifies its Memphis series with Shelby County, Tennessee, FIPS 47157. Transactions are assigned by the cardholder's residential ZIP code. The sample comprises cards represented by Affinity Solutions, aggregated by the provider. It is neither a household panel available to the analyst nor a census of spending.

## Design Record

This protocol was written on November 30, 2026, after inspecting source documentation, column names, geography, date coverage, and missingness, and before calculating post-event spending contrasts. It is a dated local analysis plan, not an independently registered protocol. All specified estimates remain in the released results, including positive estimates.

The pinned input is EconomicTracker commit `f624a1d3eb7a0a30a12e07b0d8b12922ca352438`, dated November 28, 2026. Final monthly observations extend through June 2026; July 2026 is provisional. All provisional rows are excluded. The metadata name 53 cities; 52 have observations throughout the analysis interval. The excluded city's identity and reason will be reported by the coverage check.

## Exposure and Timing

Colossus is a new large facility in a county that already had data centers. No claim of first county entry is made. Utility discussions began in March 2024. A June 2024 announcement, an October 28, 2024 supplier confirmation of the operational 100,000-GPU cluster, and a May 5, 2025 utility confirmation of 150 MW grid service are different milestones. The latter two records establish operation by their publication dates; they do not establish exact first-operation or first-connection dates.

The fixed pre-period is January 2022 through February 2024, before the documented utility discussions. The primary post-period is November 2024 through October 2025, the first twelve complete months following the supplier confirmation. Sensitivities begin in July 2024 and June 2025. Each uses six- and twelve-month horizons. The intervening months remain visible in the plots and are excluded from the baseline average. These timing alternatives assess exposure ambiguity; none is selected by its coefficient.

## Outcomes and Units

The primary outcome is arts, entertainment, and recreation (`spend_aer`). Apparel and accessories (`spend_aap`) and accommodation and food services (`spend_acf`) are complementary discretionary categories. Accommodation and food services combines travel and dining, and apparel includes necessities. Retail excluding grocery (`spend_retail_no_grocery`), total card spending (`spend_all`), and grocery spending (`spend_grf`) provide broader comparisons. Grocery is affected by household budgets and is not assumed to be an unaffected negative control.

The released values are fractional changes relative to the provider's January 2020 baseline. Convert each value x into `100 * log(1 + x)`. Differences are log points; `100 * (exp(gap / 100) - 1)` expresses a relative percentage gap. No baseline dollar weights are available, so category indexes are neither summed into dollars nor described as a household loss amount. The indexes are nominal and seasonally adjusted. Common category inflation cancels in a same-category geographic log contrast; differential local prices and household composition can still matter.

## Comparison Construction

Candidate comparison areas are all cities with complete observations for every specified outcome and month from January 2022 through May 2026, excluding Memphis and Nashville. Nashville is excluded because it shares TVA wholesale exposure. The remaining cities are comparison areas, not certified data-center-free controls. Other local data-center entry, shared suppliers, migration, and different economic shocks can contaminate the comparison.

Three methods use pre-period spending alone:

1. **Equal comparison:** equal weights across all eligible areas.
2. **Matched comparison:** equal weights across the five areas with the closest pre-period paths in the three discretionary categories.
3. **Synthetic comparison (primary):** nonnegative weights summing to one minimize mean squared discrepancies in those same three pre-period paths, with a fixed ridge penalty of 0.05 times the squared weight norm. Paths are centered within the pre-period and divided by each Memphis category's pre-period standard deviation. The same weights apply to all six outcomes.

For each outcome, subtract the pre-period mean of the Memphis-minus-comparison gap from the mean post-period gap. This is a descriptive difference in changes. A causal interpretation requires the weighted comparison to recover Shelby County's path without the project, absence of relevant spillovers, and stable measurement. Those conditions are investigated rather than imposed as established facts.

## Checks and Specification Search

Report all 108 combinations of six outcomes, three methods, three post-period starting dates, and two horizons. Rank the 54 discretionary combinations separately. Feature the largest negative estimate only with its method, category, dates, full specification range, and agreement across alternatives. The minimum is an exploratory order statistic, not an unbiased effect estimate.

Assess pre-period forecasting by fitting January 2022 through August 2023 and predicting September 2023 through February 2024. Refit the primary weights on the full pre-period for the main estimates. Recompute after removing each of the five largest-weight comparison areas. Apply the identical primary method to each eligible comparison area as a placebo target, excluding Memphis and Nashville throughout. Report ranks as descriptive diagnostics; geographic exchangeability is not established, so ranks are not randomization p-values.

A moving-block bootstrap of the twelve primary post-period monthly gaps, with circular three-month blocks, supplies a conditional time-series stability interval. It holds the baseline and fitted comparison fixed. It does not estimate uncertainty from nonrandom location choice, changing card coverage, or the missing causal counterfactual. No household-level standard error is available from these public aggregates. Report six-month-block sensitivity as well.

## Mechanism and Decision

The utility's 2023 budget proposed rate increases before xAI arrived. The 2024 annual report describes the local multi-year increases and an October 2024 TVA wholesale increase. The May 2025 utility statement says xAI paid for specified transmission upgrades and the new substation. These facts constrain a claim that a spending decline was caused by shifting this project's connection costs onto households. They do not settle all generation, capacity, environmental, or future costs.

A negative spending contrast can justify examining bill burdens, disconnections, local prices, employment, and household interviews. A positive or imprecise contrast does not establish absence of consumer harm. The study will state what the observed comparison supports and what additional evidence is needed for attribution. No result will be presented as proof of misconduct or a national welfare effect.
