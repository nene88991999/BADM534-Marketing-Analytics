---
title: "Data Centers and Electricity Prices: Internal Consistency"
subtitle: "Capacity Accounting, Statistical Reporting, and Reproducibility"
author: "By Nathan Yang"
date: "December 3, 2026"
---

# The Evidence Behind a Price Claim

A regulator considering a large electricity connection needs a credible estimate of the burden on existing customers. Credibility depends on the construction of the facility inventory, the consistency of the reported statistics, and the assumptions connecting the estimated coefficient to the proposed connection. An arithmetic contradiction can identify a reporting or data-processing problem before any causal interpretation is considered. Statistical precision and identification require separate assessment even when the arithmetic reconciles.

The retained version of *The Cost of Intelligence: Impacts of AI Data Centers on US Electricity Prices* contains one definite inconsistency in its capacity summaries. The reported count and mean for facilities above 10 MW imply **45,421.41 MW**, while the count and mean for all facilities imply **45,250.92 MW**. The subset exceeds the full inventory by **170.49 MW**. Allowing for rounding to two decimal places still leaves an excess of at least **156.395 MW**. These entries cannot simultaneously describe ordinary unweighted means of the stated nested samples of nonnegative capacity (Rana et al., 2026, Table A.3, PDF p. 38).

Other checks preserve substantial parts of the numerical presentation. All 48 regression coefficient–standard-error pairs have significance stars compatible with rounded inputs and a two-sided normal reference. Both reported all-high operating-characteristic combinations can be reconciled with their component coefficients, SEs, and p-values. Ten synthetic-control summary statistics reconcile with the 83 utility rows. The checks also identify discrepancies between prose and tables, including Virginia capacity, the earlier residential slope, and the baseline industrial-price comparison.

The capacity inconsistency establishes that at least one number, sample label, or construction rule requires correction. Its location in a descriptive table does not reveal whether the regression treatment variables are affected. The evidence does not identify deliberate fabrication. A corrected facility extract and a reproducible chain from that extract to the regression would determine the empirical consequences.

The assessed source is the 42-page manuscript dated September 30, 2026, with SSRN revision metadata of October 12. Page references use the retained PDF's physical page numbers; PDF pages 36–42 contain the appendix. The [original PDF](RanaKapsNetessine_WorkingPaper2026.pdf), [earlier power assessment](DEEPER_POWER_ASSESSMENT.md), and [programs and numerical outputs](../../03_Data_and_Code/Data_Center_Power/README.md) provide the source and calculations. The empirical utility panel has not been re-estimated.

# Capacity Accounting

## A Subset Cannot Exceed Its Full Inventory

Table A.3 describes individual facility power ratings in MW. Its first two columns report all data centers and the subset above 10 MW. There are 1,758 facilities in the full inventory and 1,061 in the subset, leaving 697 smaller facilities. Multiplying each count by its mean gives the total capacity implied by that column.

| Quantity | All Facilities | Facilities Above 10 MW |
|:---|---:|---:|
| Count | 1,758 | 1,061 |
| Reported mean, MW | 25.74 | 42.81 |
| Implied total, MW | 45,250.92 | 45,421.41 |
| Lowest total allowed by rounding, MW | 45,242.130 | 45,416.105 |
| Highest total allowed by rounding, MW | 45,259.710 | 45,426.715 |

The rounding bounds give the inconsistency every opportunity to disappear: the full inventory receives its largest possible total and the subset its smallest possible total. The subset still exceeds the inventory. No assumption about a minimum positive rating is needed. Even allowing the remaining facilities to have zero capacity cannot reconcile these columns.

The implied mean of the omitted facilities makes the contradiction concrete. With $N=1{,}758$ and $n=1{,}061$, the omitted group's mean would have to satisfy

$$
\bar x_{\mathrm{small}}
=\frac{N\bar x_{\mathrm{all}}-n\bar x_{\mathrm{large}}}{N-n}
=\frac{45{,}250.92-45{,}421.41}{697}
=-0.24461\text{ MW}.
$$

The calculation uses capacity totals for the same inventory and date. Across the full rounding envelopes, this omitted mean lies between **−0.26483 and −0.22438 MW**. Table A.3 reports a positive minimum of 0.01 MW. These descriptions are incompatible.

The contradiction is approximately 0.38% of the reported full-inventory total before rounding adjustments. Its numerical size does not by itself measure regression bias. A mistaken summary-table cell could leave the regression unchanged. A facility merge, repeated project record, capacity-unit error, or inconsistent inventory date could affect treatment construction and its distribution across utilities. The present evidence does not select among those possibilities or identify which entry should be replaced.

## Checks Within the Same Table That Pass

The developer counts reconcile exactly: 505 cloud-provider facilities plus 556 third-party facilities equal the 1,061 facilities above 10 MW. Their reported means imply a combined capacity of

$$
505(49.40)+556(36.83)=45{,}424.48\text{ MW}.
$$

This total differs from the large-facility column by 3.07 MW, which is compatible with rounding. A concrete feasible construction holds both developer means at their printed values and sets the combined mean to $45{,}424.48/1{,}061=42.81289$ MW. That mean rounds to 42.81 MW. The discrepancy therefore supplies no contradiction.

Each of the five columns also passes a separate feasibility check using its count, minimum, conventional sample median, mean, and maximum. These checks consider each column independently. Their success cannot repair the inconsistency between the full inventory and its subset. No capacity standard deviation is reported in Table A.3, so a check comparing a reported SD against the minimum variance implied by the range cannot be completed for this table.

Table A.2 provides another useful cross-check. The capacities reported for Amazon, Microsoft, Google, and Facebook sum to 24,948.14 MW. The cloud-provider column of Table A.3 implies 24,947.00 MW. The difference is 1.14 MW and the rounding envelopes overlap. Moreover, the latter column has an explicit size restriction, so equality with an unrestricted developer inventory would require that restriction to be immaterial. These entries provide no evidence of a further contradiction.

## Virginia Capacity Requires Reconciliation

The text on PDF p. 13 gives Virginia Electric & Power 6.7 GW and directs the reader to Table A.1 for the utility capacities. Table A.1 reports 7,444.61 MW, equivalent to 7.44461 GW. The difference is **744.61 MW**, or approximately 11.1% of the prose value. Rounding 6.7 GW to one decimal place allows 6.65–6.75 GW, which cannot contain the appendix value.

A different inventory date, facility restriction, or service-territory mapping could explain this discrepancy. The two passages do not specify such a difference. Reconciliation requires the relevant snapshot, utility identifier, facility membership, and aggregation rule. This finding is a disagreement between presentations whose intended comparability needs confirmation; the Table A.3 contradiction already follows from labels within a single table.

# Reconstructing Statistical Reporting

## Significance Stars and Rounding

Tables 1–7 contain 48 coefficient–SE pairs. Their notes specify utility-clustered standard errors and thresholds of 10%, 5%, and 1%. For each pair, the calculation allows the coefficient and SE to vary within the intervals implied by their printed precision, then computes the attainable range of two-sided p-values. The normal reference is checked first. A separate $t_{G-1}$ calculation uses the reported number of treated utilities $G$ as a sensitivity analysis.

**Every reported star category is feasible under the normal reference.** This result concerns compatibility with the published numbers. It does not establish that the actual estimation software used a normal reference, validate the clustered covariance estimator, or demonstrate that any particular unrounded coefficient generated the printed stars. The procedure, finite-sample correction, and unrounded estimation output would resolve those questions.

Two apparent discrepancies illustrate the value of allowing for rounding. Table 3's recent residential MW coefficient is 0.004 with SE 0.002 and one star. Direct division of the printed values gives a normal p-value of 0.0455, apparently suggesting two stars. However, a coefficient of 0.0036 and SE of 0.0020 display as the published pair and give a p-value of about 0.0719. The printed one-star result is feasible. Table 5's utilization baseline, 0.006 with SE 0.003 and one star, also passes the rounding-aware check.

The preferred residential ratio coefficient remains a consequential boundary case. The printed pair 0.261 and 0.158 gives a normal p-value of **0.09856**. Its normal p-value envelope is **0.09685–0.10027**. With 41 utilities and a $t_{40}$ reference, the attainable interval is **0.10467–0.10811**, entirely above 10%. This is the only star category that fails the $t_{G-1}$ sensitivity among the 48 pairs. The paper's reference distribution is therefore material to the threshold claim. The calculation does not establish that $t_{40}$ is the correct sampling law for this synthetic-control regression.

## Linear Combinations and Covariance

For a utility classified as high on all three operating characteristics, Table 5's MW coefficients sum to $0.028-0.005-0.010-0.015=-0.002$, agreeing with the prose. The ratio coefficients sum to $1.326-0.675-0.365-0.521=-0.235$, compared with −0.23 in the prose. The joint rounding intervals overlap. Both the reported MW p-value of 0.75 and ratio p-value of 0.41 are feasible when the rounding restrictions on the components, combined estimate, and combined SE are imposed together.

A feasible normal-reference example for the ratio combination uses component coefficients 1.3264, −0.6746, −0.3646, and −0.5206, which round to Table 5's entries. Their sum is −0.2334. A combined SE of 0.2851 rounds to 0.29 and gives a p-value that rounds to 0.41. This is an arithmetic witness, not a reconstruction of the empirical covariance matrix.

The variance of a sum depends on the covariances among its components. Adding the four reported squared SEs would impose zero covariance, a restriction unsupported by the table. The individual SEs do not contradict the reported combination SEs: the latter lie inside the feasible ranges for a positive-semidefinite covariance matrix with those diagonal entries. The matrix itself remains necessary to reproduce the inference and any other subgroup contrasts.

The developer equality test in Table 4 reports $p=0.101$. A one-restriction normal/Wald interpretation implies a contrast SE of about 0.539 for the difference $1.042-0.158=0.884$. Together with the marginal SEs of 0.477 and 0.160, this corresponds to a feasible coefficient correlation of approximately −0.245. The equality-test p-value therefore does not contradict the marginal SEs. Its description as marginally significant needs a threshold qualification: the full rounding interval **0.1005–0.1015** exceeds the table's 10% cutoff. A nearly identical p-value on the other side of 0.10 would contain nearly identical substantive information.

# Prose, Magnitudes, and Sample Definitions

## Residential Comparisons

The treatment-window discussion on PDF p. 25 compares a recent residential effect of 0.37 with an earlier effect of **0.28**. The corresponding earlier estimate in Table 2, column 4, is **0.261**, which rounds to 0.26 at two decimal places. The rounding intervals do not overlap. The comparison should identify the specification behind 0.28 or use the reported coefficient. The printed estimates still imply a larger point estimate in the recent window, but a test of the change requires their joint sampling covariance and a comparable target population.

The opening sentence on PDF p. 24 describes the residential estimates as positive. Table 2, column 3, reports **−0.060**, with SE 0.174. The preferred fixed-effects estimate is positive, so its directional statement survives. A description encompassing every residential specification would need to preserve the negative unrestricted ratio estimate.

The reliability discussion on PDF p. 29 groups Table 5 columns 2, 4, 6, and 8 as suggesting smaller effects at lower-reliability utilities. Column 6's outage interaction is **+0.193**, with SE 0.447. The other three interactions are negative. Directional consistency across all four specifications is therefore unsupported. All four outage interactions are imprecise, and their signs do not establish the proposed infrastructure mechanism.

## Baselines and Percentage Translations

PDF p. 15 describes 2020 industrial prices at data-center utilities as almost 37% lower than prices at other utilities. Table A.4's corresponding averages are $67.84 and $101.31/MWh. Using the latter as the comparison denominator gives **33.04% lower**. The residential averages, $123.59 and $133.17/MWh, give **7.19% lower**, consistent with the text's 7%. The industrial comparison needs its actual sample and weighting rule, or a corrected percentage.

The preferred industrial ratio coefficient, 0.807, applied to the paper's reference exposure of $100(456/6{,}804)$ percentage points, gives **$5.4085/MWh**. Relative to Table A.4's 2020 industrial price, that is **7.97%**, compared with 8.1% in the prose. Relative to the $34.30/MWh increase from 2020 to 2025, it is **15.77%**, compared with 15.7%. The smaller differences could involve unreported reference values, rounding sequences, or different averages. They should be reconciled through an explicit denominator and full-precision calculation; they do not have the same evidentiary force as the capacity contradiction.

The corresponding residential calculation gives **$1.7492/MWh**, **1.4153%** of the 2020 price, and **4.0435%** of the increase through 2025. These are compatible with the displayed $1.7/MWh, 1.4%, and 4.0% summaries. The calculation still uses a ratio of average capacity and average peak demand. It does not establish the average of utility-specific exposure ratios or a customer-weighted national price effect. That interpretive distinction is developed in the [power assessment](DEEPER_POWER_ASSESSMENT.md).

## Sample Accounting

The source describes 561 eligible large facilities and a bundled-service restriction that leaves 385 facilities across 42 utilities (PDF pp. 13–16). This implies 176 exclusions and a retained share of 68.6%. The counts are feasible. Facility-level identifiers and exclusion reasons are needed to verify membership, repeated records, capacity aggregation, and whether operating dates align with the utility-quarter treatment anchors.

The industrial and residential donor tables contain 42 and 41 distinct utility names. The only name present in the industrial table and absent from the residential table is **Tennessee Valley Authority**. This matches the reported difference of one utility. Main regression observations differ by 21, from 648 to 627, which is feasible for one additional utility in a post-anchor panel covering up to 24 quarters. Exact alignment still requires row keys because missing observations could also differ among the common utilities.

The recent-window specifications contain 41 industrial utilities with 418 observations and 40 residential utilities with 404 observations. Their difference of 14 observations is feasible within a maximum 16-quarter window. The outage specifications lose one residential utility and five observations. The cost regressions retain 22 utilities and 377 observations, or 21 and 219 in the recent window. Every regression column passes the broad restriction that its observation count lies between one and the maximum possible number of post-anchor quarters per utility. These checks establish arithmetic feasibility. They do not establish identical composition, balanced panels, or unchanged estimands across specifications.

# Donor Diagnostics and Repeated Outputs

## Donor Summaries Reconcile

Tables B.6 and B.7 contain 42 industrial and 41 residential donor-diagnostic rows. Recomputing means, medians, and linearly interpolated 90th percentiles from those rows reproduces Table B.5 after rounding.

| Statistic | Industrial | Residential |
|:---|---:|---:|
| Mean pre-treatment RMSPE | 4.498429 | 3.504195 |
| Median pre-treatment RMSPE | 2.810 | 2.485 |
| 90th percentile RMSPE | 12.2282 | 6.453 |
| Median positive donor count | 6 | 6 |
| Median largest donor weight | 0.376 | 0.341 |

RMSPE is measured in dollars per MWh. For all 83 rows, the reported largest weight is compatible with a nonnegative donor-weight vector summing to one: its rounding interval intersects $[1/K,1]$, where $K$ is the number of positive-weight donors. This condition supplies a necessary marginal check. Full donor vectors are needed to assess exact normalization, donor identity, reuse across treated utilities, and dependence induced by overlapping controls. Good reconciliation of donor summaries does not establish post-treatment counterfactual validity.

## Duplicate Screening Has a Defined Scope

Among the 50 transcribed coefficient–SE pairs, including two prose combinations, only the residential MW pair **0.005, 0.002** repeats. It appears in Table 2's specifications with and without fixed effects. Rounded equality across related specifications is plausible. This pair supplies no evidence of copied numerical results across unrelated outcomes.

The source PDF contains ten embedded raster images. Their decoded image payloads have ten different SHA-256 hashes, so the exact-payload check finds no duplicated embedded image. Figures 5 and 6 also display visibly different industrial and residential paths. Hash inequality does not rule out a reused curve that has been recolored, relabeled, resized, or plotted within a different image. No numerical event-time series or interval arrays were available, so a value-by-value comparison of plotted estimates was not performed.

The shaded regions in Figures 5–6 also require a reproducible definition, including coverage level, resampling or variance procedure, weights, and the number of utilities contributing at each event time. Their captions specify the anchor and pre-period but do not supply all those ingredients. An apparent increase in the later average gap can reflect changing cohort composition as well as changing effects. Pixel similarity or a readable graph cannot resolve that issue.

# Reproducibility and Consequences for Interpretation

The source package available for this assessment includes the paper and attributed numerical transcriptions. A public replication archive was not located in the checked SSRN record, the paper entry on the first author's website, the second author's dedicated paper page, or exact-title web searches on December 3, 2026. This describes the checked locations and date; it does not establish that code or data are unavailable through every channel. No author was contacted.

The distinction between computational reproduction and validation of empirical inputs is essential. A program can reproduce estimates from imposed or calibrated data without establishing the provenance of observed facilities, outcomes, or treatment dates. The methodological lesson drawn from the Giorcelli–Li discussion is to inspect the replication description and the data-generating process alongside the outputs (Tadepalli, 2026). There is no evidence in the materials checked here that the data-center study uses calibrated synthetic input data. Its synthetic controls are estimated counterfactuals, which is a different use of the word synthetic.

The most useful replication materials would connect each level of the analysis. A dated facility inventory should preserve stable identifiers, capacity units, activation dates, developer classifications, utility matches, and exclusions. An intermediate utility-quarter panel should document EIA and FERC joins, customer classes, price denominators, costs, inflation adjustment, and missingness. Estimation files should preserve donor eligibility and weights, treatment anchors, fixed-effect definitions, unrounded estimates, full covariance matrices, reference distributions, and graph data. Restricted source records could be accompanied by access instructions and executable construction code rather than republished without permission.

The correction sequence has a direct economic purpose. First, reconcile the full and large-facility totals and the Virginia inventory. Second, propagate any changed records through cumulative utility capacity, peak-demand ratios, developer groups, and treatment timing. Third, rerun the affected estimates, covariance calculations, and figures, reporting which conclusions change. A purely typographical correction could leave every regression result unchanged; a construction error requires an empirical rerun.

The existing power findings continue to constrain the public interpretation. At the reference exposure, the preferred residential coefficient has a normal 95% interval of approximately **−$0.33 to $3.82/MWh**, and its one-sided 95% upper bound is **$3.49/MWh**. That leaves several consequential positive margins unresolved. Positive industrial effects and the strong MW-based industrial-experience interaction remain part of the reported evidence. A credible approval decision requires corrected descriptive accounting and uncertainty appropriate to the burden the regulator intends to rule out.

# Mathematical Appendix: Feasibility and Rounded Inputs

## Rounding Envelopes

\begin{assumption}[Printed Precision]\label{assumption:consistency-rounding}
Each displayed decimal is rounded to the nearest unit of its last printed decimal place. Sample counts are exact integers. Closed intervals are used as conservative envelopes at rounding ties.
\end{assumption}

\noindent Under Assumption \ref{assumption:consistency-rounding}, a printed value $a$ with $d$ decimal places lies in $[a-h,a+h]$, where $h=10^{-d}/2$. For a sample of size $n$, its total lies in $[n(a-h),n(a+h)]$. For a nonnegative variable and nested samples $S\subseteq A$, the identity $\sum_A x=\sum_S x+\sum_{A\setminus S}x$ implies $\sum_A x\geq\sum_S x$. The Table A.3 intervals violate this necessary condition. The conclusion requires the displayed columns to use the same capacity definition and inventory; a different construction would need to be disclosed in their labels or notes.

## Mean Bounds Given a Median and Endpoints

For ordered observations with minimum $L$, maximum $U$, and conventional sample median $m$, the smallest and largest possible means provide a separate check. With $n=2k+1$, $n\geq5$, the sharp bounds are

$$
\frac{kL+km+U}{n}\leq\bar x\leq\frac{L+km+kU}{n}.
$$

With $n=2k$, $n\geq4$, they are

$$
\frac{(k-1)L+km+U}{n}\leq\bar x\leq\frac{L+km+(k-1)U}{n}.
$$

The bounds follow by placing all unrestricted lower observations at the minimum or median and all unrestricted upper observations at the median or maximum, while preserving both endpoints. For even samples, the two central observations must average to $m$. Choosing both at $m$ attains the extrema. The calculation relaxes $L$, $m$, and $U$ to their rounding intervals before comparing the reported mean. Independent linear programs over sorted observations verify both parity cases in the accompanying tests.

## P-Value Envelopes and Combined Standard Errors

For a two-sided symmetric reference distribution with cumulative distribution function $F$, a statistic $|b|/s$ gives $p=2[1-F(|b|/s)]$. If the absolute-coefficient envelope is $[b_L,b_U]$ and the strictly positive SE envelope is $[s_L,s_U]$, monotonicity gives

$$
2[1-F(b_U/s_L)]\leq p\leq2[1-F(b_L/s_U)].
$$

This is a reference-distribution calculation, with $F$ set to the normal distribution or separately to $t_{G-1}$. A reported star category is compatible when the attainable p-values intersect its specified threshold interval. For a reported sum, the program first intersects the sum of component envelopes with the envelope of the reported total, so compatibility must hold jointly.

Given marginal SEs $s_1,\ldots,s_J$ and an otherwise unrestricted positive-semidefinite covariance matrix, the feasible SE of their sum ranges from $\max(0,2\max_j s_j-\sum_j s_j)$ to $\sum_j s_j$. The upper bound aligns the component errors; the lower bound follows from the polygon inequality. Table 5's printed marginal SEs allow 0–0.028 for the joint MW sum and 0–1.798 for the ratio sum. The reported 0.006 and 0.29 lie inside these ranges. Feasibility supplies no estimate of the empirical covariances.

# Sources and Reproduction

Rana, Vishrut, Christian Kaps, and Serguei Netessine (2026). *The Cost of Intelligence: Impacts of AI Data Centers on US Electricity Prices*. September 30 manuscript; SSRN revision metadata October 12. [SSRN record](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7580459), [retained reading copy](RanaKapsNetessine_WorkingPaper2026.pdf). Numerical source locations are recorded beside the findings and in the input CSV files.

Tadepalli, Karthik (2026). *Uncovering research errors with AI audits*. December 2. [Blog](https://blog.karthiktadepalli.com/p/giorcelli-li). Used for the approach of checking arithmetic feasibility, statistical reporting, repeated outputs, and replication provenance. Findings about the data-center paper are original calculations from its retained PDF.

## Documentary Premises and Assignment History

The [methodological-form case](../55_Identification_and_Consumer_Protection/METHODOLOGICAL_FORM_AND_EVIDENCE.md) adds a separate evidential question: do the source records support the institutional account on which identification depends? Its published historical case concerns the 2019 Italian management-transfer study, distinct from the Giorcelli–Li discussion above. For the electricity paper, apply the question to exposure dates, participating utilities, and the relation between revenue per MWh and household burden. A reproducible regression and consistent table totals would leave these interpretation conditions to be assessed. The comparison establishes no allegation that the electricity-study data were fabricated.
