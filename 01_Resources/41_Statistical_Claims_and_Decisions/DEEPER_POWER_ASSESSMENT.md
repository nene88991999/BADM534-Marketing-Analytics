---
title: "Data Centers, Electricity Prices, and Statistical Power"
subtitle: "Precision, Small-Effect Claims, Heterogeneity, and Identification"
author: "By Nathan Yang"
date: "December 3, 2026"
---

# The Regulatory Decision and the Evidence

A regulator deciding whether to approve a large new electricity connection needs to know how much existing customers could pay, which contractual protections change that burden, and how reliably the available evidence rules out a consequential increase. A test against an exactly zero price effect answers only part of that question. A useful assessment specifies a price threshold and asks whether the estimated effect is sufficiently precise to place its upper bound below that threshold.

The preferred residential estimate in *The Cost of Intelligence: Impacts of AI Data Centers on US Electricity Prices* is positive. At the paper's reference exposure, it implies **$1.75/MWh**, with a normal 95% interval of **−$0.33 to $3.82/MWh** and a one-sided 95% upper bound of **$3.49/MWh**. Conditional on the model and reported standard error, increases of $1, $2, and $3/MWh remain unresolved. An increase of $4/MWh is excluded by this one-sided calculation. This distinction places a useful limit on the criticism: the study contains information against sufficiently large average effects, while its precision is inadequate for several tighter definitions of a small increase.

Three further findings materially affect interpretation. First, the regression uses post-entry observations with utility fixed effects, so the initial capacity addition is absorbed into those fixed effects. Applying the fitted slope to all cumulative additions therefore requires a common-effect restriction across initial and subsequent additions. Second, the reported developer comparison has a joint p-value of 0.101. Separate significance levels do not establish which developer type imposes the larger burden. Third, the insignificant electricity-sales coefficient is compatible with substantial net demand increases, including hypothetical utilization of 25% or 50% of rated capacity over a full quarter. That result does not isolate infrastructure costs as the mechanism.

The assessment uses the retained 42-page working paper dated September 30, 2026, with SSRN revision metadata of October 12, 2026. All page references below refer to that PDF; Appendix B occupies PDF pages 40–42. The empirical sample restricts the large-facility additions to bundled electricity-service territories, leaving 385 additions across 42 utilities (pp. 15–16). The source contains 41 residential treated utilities and 627 post-anchor utility-quarter observations in the main residential specification. The industrial specification has 42 utilities and 648 observations. Cost regressions cover 21 or 22 utilities. The numerical inputs comprise 50 published coefficient–standard-error pairs, including two linear combinations reported in the prose, and 83 utility-level donor diagnostics. These are aggregate reconstructions and conditional design calculations. The underlying utility panel, full covariance matrices, donor identities and weights, and estimation code were unavailable for this assessment. The [source paper](RanaKapsNetessine_WorkingPaper2026.pdf) and [reproducible analysis](../../03_Data_and_Code/Data_Center_Power/README.md) retain the relevant provenance.

# What the Main Residential Estimate Can Establish

## The Reference Exposure and Its Units

Table 2, column 4 reports a coefficient of 0.261 with utility-clustered standard error 0.158. The treatment unit is one percentage point of cumulative data-center capacity divided by pre-anchor utility peak demand. The outcome is average residential electricity revenue per MWh. The paper's illustration uses 456 MW of added capacity and 6,804 MW of peak demand (pp. 22–24). Holding this reference exposure fixed gives

$$
x_0=100\frac{456}{6{,}804}=6.70194,
\qquad
\widehat\delta=x_0(0.261)=1.74921,
\qquad
s=x_0(0.158)=1.05891.
$$

Here $x_0$ is measured in exposure percentage points, while $\widehat\delta$ and $s$ are dollars per MWh. The exposure is a ratio of reported means. It does not establish the average of utility-specific exposure ratios, a customer-weighted national effect, or the effect on a particular household's bill. The calculations condition on this exposure and omit uncertainty in its estimated components. A population average of heterogeneous responses would require the underlying utility exposures, slopes, and target weights.

## Detection Power

To distinguish reported-table sensitivity from a full simulation of the empirical design, the calculations use a fixed standard error and an explicitly hypothetical true effect. The inference model is stated formally in the mathematical appendix. At a two-sided 5% significance level, the probability of rejecting zero is

$$
\pi(\delta;s)=
1-\Phi\left(z_{0.975}-\frac{\delta}{s}\right)
+\Phi\left(-z_{0.975}-\frac{\delta}{s}\right).
$$

The two terms cover rejection in the positive and negative tails. $\Phi$ is the standard-normal cumulative distribution function. Holding $s=1.05891$ fixed, the calculation asks how often the test would detect each specified effect across repetitions.

| Hypothetical True Increase, $/MWh | Power at 5% | Power at 10% |
|---:|---:|---:|
| 0.50 | 7.6% | 13.8% |
| 1.00 | 15.7% | 24.7% |
| 1.50 | 29.4% | 41.1% |
| 2.00 | 47.2% | 59.7% |
| 3.00 | 80.9% | 88.3% |
| 4.00 | 96.5% | 98.4% |

The exact normal 80% minimum detectable effect is $2.97/MWh; the 90% threshold is $3.43/MWh. The latter is close to twice the reported point estimate. These thresholds describe sensitivity to specified alternatives. They do not estimate the true effect, explain why this particular estimate is weakly significant, or assign a probability to the null hypothesis. Calculating power at the observed coefficient would add little beyond its test statistic, so the displayed alternatives use round monetary benchmarks.

![Detection power and the probability of excluding a positive harm margin. Both panels hold the reported residential standard error fixed at $1.05891/MWh and use the reference exposure of 6.70194 percentage points. The right panel uses a one-sided 5% test; its horizontal axis changes the margin, while each curve holds the true effect fixed. The dotted line marks 80% power.](../../03_Data_and_Code/Data_Center_Power/results/detection_and_reassurance.png)

## Power to Establish a Small Effect

A claim that the effect is below a positive margin $\Delta$ requires testing $H_0:\delta\geq\Delta$. A one-sided 5% test rejects when $\widehat\delta+1.64485s<\Delta$. Its power is

$$
\pi_{<\Delta}(\delta;s)=
\Phi\left(\frac{\Delta-\delta}{s}-z_{0.95}\right).
$$

The relevant distance is the gap between the true effect and the acceptable upper margin. Even a precisely estimated positive effect can fail a sufficiently demanding small-effect test. Conversely, a study could exclude a large harm margin while remaining inconclusive about an exactly zero effect.

| Positive Margin, $/MWh | Chance of Excluding Margin if True Effect is Zero | Observed One-Sided p-Value | Excluded at 5%? |
|---:|---:|---:|:---|
| 1 | 24.2% | 0.760 | No |
| 2 | 59.6% | 0.406 | No |
| 3 | 88.3% | 0.119 | No |
| 4 | 98.4% | 0.0168 | Yes |
| 5 | 99.9% | 0.00107 | Yes |

The observed evidence and the design's potential performance answer different questions. The design would often exclude $3/MWh if the true effect were zero, yet the observed positive estimate fails that test. This failure is therefore more informative than simply describing every comparison as underpowered. It remains possible that the true effect is small, but the observed estimate does not establish the tighter bound.

An 80% chance of excluding $1/MWh when the true effect is zero requires a standard error no larger than $0.402/MWh. Relative to the reported $1.059, that corresponds to **6.93 times the information** under the benchmark relationship information $\propto1/s^2$. For a $2 margin, the corresponding standard error is $0.804 and the information ratio is 1.73. If the true effect is $1 and the margin is $2, the required gap is again $1, yielding the same 6.93 ratio. These are precision targets. Dependence, exposure variation, donor quality, and bias determine how additional utilities or periods translate into information, so multiplying 41 utilities or 627 observations by these ratios would not provide a defensible sample-size recommendation.

Two-sided equivalence is stricter. A two-one-sided-tests procedure requires the entire 90% interval to lie inside $(-\Delta,\Delta)$. With the reported standard error, the 90% half-width is $1.742/MWh. Equivalence within ±$1 is therefore impossible for any realized point estimate under this fixed-SE procedure. If the true effect is zero, the chance of establishing equivalence within ±$2 is only 19.3%; within ±$3 it is 76.5%. Positive harm exclusion and symmetric equivalence should be chosen according to the decision rather than used interchangeably.

## What a Small Share of Historical Growth Means

Using the reported residential price increase of $43.26/MWh, the reference estimate is 4.04% of historical growth. The one-sided upper bound corresponds to 8.07%; the upper endpoint of the two-sided 95% interval corresponds to 8.84%. These calculations hold both the exposure and historical denominator fixed. Thus, the model does provide evidence against data centers explaining most of that measured price increase at this reference exposure.

The managerial significance of a price increment requires an additional comparison. For a household using a fixed 1 MWh each month, $3.49/MWh corresponds to $3.49 per month or about $41.89 per year in a hypothetical constant-price scenario. Other consumption levels scale this illustration proportionately. It is not an estimated household bill effect. A historical growth share can be small while the dollar burden remains relevant to particular households, and a residual growth share does not identify which other forces caused the remaining increase.

# Heterogeneity and Comparative Claims

## Cloud and Other Developers

Table 4, column 4 estimates a residential slope of 0.158 (SE 0.160) for Google, Amazon, Meta, and Microsoft, and 1.042 (SE 0.477) for all other developers. The classification is based on developer identity. It does not directly measure contractual protection, ownership of generation, co-location arrangements, or the business model of every facility.

| Developer Group | Slope | Individual Normal 95% CI | One-Sided 95% Upper Bound |
|:---|---:|:---|---:|
| Four cloud developers | 0.158 | [−0.156, 0.472] | 0.421 |
| Other developers | 1.042 | [0.107, 1.977] | 1.827 |

All entries are dollars per MWh per exposure percentage point. The cloud estimate permits a sizeable positive slope. For a **hypothetical common exposure of 5 percentage points**, its point estimate is $0.79/MWh and its one-sided upper bound is $2.11/MWh. At 10 percentage points, these become $1.58 and $4.21/MWh. Neither scenario is the observed mean exposure of that developer subgroup. The multiplication maintains the paper's linear constant-slope model and does not establish support for extrapolation to those doses.

The relevant comparison between developers is the difference in slopes, 0.884. Its standard error depends on their covariance:

$$
s_{T-C}=
\sqrt{s_T^2+s_C^2-2\rho s_Ts_C}.
$$

Here $\rho$ is the correlation between the two coefficient estimates. The marginal standard errors alone allow $s_{T-C}$ to range from 0.317 to 0.637. Assuming independence would give 0.503, but the regressors enter the same regression and independence is not supplied by the table.

The paper reports the appropriate joint Wald p-value, **0.101** (p. 26). This is slightly above a 10% threshold, although the prose calls it marginally significant. Under a one-degree-of-freedom chi-square reference, inversion of the rounded p-value gives an approximate contrast SE of 0.539 and a 95% interval of **[−0.172, 1.940]**. An $F_{1,40}$ reference instead implies SE 0.527 and an interval of approximately **[−0.180, 1.948]**. These are conditional reconstructions, not recovered entries of the authors' covariance matrix. Both show that equality and a substantial positive developer difference remain compatible with the reported test.

The 80% normal MDE using the first reconstructed SE is 1.51 slope units, substantially above the observed 0.884 contrast. Nevertheless, low power does not establish a positive developer difference. The defensible interpretation is that the estimated slopes differ in the suggested direction while the joint comparison remains imprecise. Developer location choice, contracting, utility characteristics, and load mix also differ, so a causal statement about changing developer identity or contract terms requires more than this subgroup association.

## Recent Expansion Versus the Full Window

The residential ratio coefficient is 0.371 (SE 0.176) for 2022–2025, compared with 0.261 (SE 0.158) for 2020–2025. The later-window coefficient is individually positive at 5% under both the normal calculation and a $t_{39}$ sensitivity. That is meaningful evidence within the later-window specification. A claim that the effect *increased* requires a test of the 0.110 difference.

The samples and periods overlap. The difference's standard error is

$$
\sqrt{0.176^2+0.158^2-2\rho(0.176)(0.158)}.
$$

At zero correlation, the corresponding 95% interval is approximately [−0.354, 0.574]. A positive difference reaches a two-sided 5% normal threshold only if the coefficient correlation exceeds **0.949**. Such a high correlation is possible, but the published marginal standard errors do not establish it. The missing covariance therefore prevents a conclusion about a statistically established increase. Moreover, changing the treatment anchor and observation window can change the target population, exposure histories, donor eligibility, and weighting. A formal covariance calculation would resolve the sampling comparison without automatically resolving those estimand differences. The prose's reference to 0.28 on p. 25 also differs from the 0.261 reported in Table 2; this assessment uses the table value.

![Covariance sensitivity for two comparisons. Each curve gives the lower endpoint of a normal 95% confidence interval for a difference as the assumed correlation between its coefficient estimates changes. The developer comparison has a published joint p-value; the recent-versus-full-window comparison does not supply a covariance. Correlations on the horizontal axis are scenarios.](../../03_Data_and_Code/Data_Center_Power/results/contrast_covariance.png)

## Industrial and Residential Incidence

The same covariance issue also affects the comparison between industrial and residential incidence. The preferred ratio estimates differ by 0.546, with marginal SEs of 0.238 and 0.158. At zero correlation, a normal 95% interval for that difference is approximately [−0.014, 1.106]; positive covariance would narrow it. Because the outcomes share utilities but have separately fitted counterfactuals and one sample differs by a utility, their covariance and the intended common population must be specified. A smaller residential point estimate alone does not establish a statistically identified difference in incidence.

## Utility Characteristics and the Case for Targeted Siting

Table 5, column 8 includes capacity interactions with high utilization, high outage minutes, and high industrial experience. The interaction coefficients are differences in slopes relative to the omitted group, conditional on the other included interactions. They are not the high-group slopes themselves. Although Equation 23 describes reporting group-specific slopes directly, Table 5 labels and numerical combinations show interaction increments. Their interpretation should follow the displayed specification.

| Ratio Interaction | Estimate | Normal 95% CI | 80% MDE |
|:---|---:|:---|---:|
| High utilization | −0.675 | [−1.455, 0.105] | 1.115 |
| High outage minutes | −0.365 | [−1.010, 0.280] | 0.922 |
| High industrial experience | −0.521 | [−1.493, 0.451] | 1.390 |

Units are dollars per MWh per exposure percentage point. These intervals allow both appreciable reductions and modest increases in the slope. The utilization interaction is significant at 10% under the rounded normal and $t_{39}$ calculations; none of these three interactions is individually significant at 5%. The results supply uncertain directional evidence for the preferred ratio model's proposed operating mechanisms.

The evidence differs across functional forms. In the joint MW model, the high-experience interaction is −0.015 with SE 0.003, giving a normal p-value about $5.7\times10^{-7}$. Even a three-test Bonferroni comparison of the joint MW interactions leaves it clearly significant. Thus, the blanket statement that all heterogeneity results are unsupported would be incorrect. The narrower issue is that the strength and interpretation of the evidence depend materially on the treatment scale and the corresponding restrictions on heterogeneous responses.

The paper also reports the fitted slope for a utility that is high on all three characteristics: −0.23 (SE 0.29) in the ratio model. Its 95% interval is [−0.798, 0.338], and its one-sided upper bound is 0.247. At a hypothetical 5-percentage-point exposure, that bound is $1.24/MWh. This result can support some conditional upper-margin claims, despite failing to reject zero. It does not establish zero impact or absence of harm for every utility with those characteristics.

The combined specification adds three capacity-by-indicator interactions. It does not estimate a separate unrestricted slope for each of the eight possible characteristic combinations. The all-high slope is the sum of four fitted coefficients, and its reliability depends on observations supporting that combination and on the additive restriction. Counts, exposure variation, and influential utilities for all eight cells are needed before using the result to rank future project locations. Dividing characteristics at terciles further reduces information about continuous gradients and potentially sharp thresholds. These are reasons to assess support and functional form, rather than to infer an automatically smaller effective sample from the tercile labels alone.

![Selected individual normal 95% intervals from Tables 2–5. All coefficients share the ratio-treatment unit. Squares denote operating-characteristic interaction increments; circles denote direct group or pooled slopes. The intervals are marginal and do not represent simultaneous coverage or tests of differences between plotted estimates.](../../03_Data_and_Code/Data_Center_Power/results/ratio_precision.png)

# The Sales Result and the Proposed Cost Mechanism

Table 7, column 1 reports 291 additional MWh of quarterly utility sales per added MW of capacity, with SE 493. The 95% normal interval is **[−675, 1,257] MWh per MW**, and the 80% MDE is **1,381 MWh per MW**. The interval is wide relative to several economically meaningful electricity-use scenarios.

For a transparent comparison, suppose one additional MW is available for a complete 2,190-hour quarter, utilization is constant, all incremental demand appears in the mapped utility's sales, and other customer demand does not offset it. At utilization $u$, the implied net sales effect is $2{,}190u$ MWh per MW.

| Hypothetical Utilization | Net MWh per MW per Quarter | Power Against Zero | Inside Reported 95% Interval? |
|---:|---:|---:|:---|
| 10% | 219.0 | 7.3% | Yes |
| 25% | 547.5 | 19.9% | Yes |
| 50% | 1,095.0 | 60.3% | Yes |
| 75% | 1,642.5 | 91.5% | No |
| 100% | 2,190.0 | 99.3% | No |

The evidence is informative against very large net sales effects under these conditions. It leaves smaller but substantial demand effects unresolved. At 25% utilization, roughly four in five repetitions would fail to detect the added sales; at 50%, roughly two in five would fail. These calculations explain why the observed null test does not sharply distinguish an infrastructure mechanism from a demand-related mechanism.

The paper acknowledges that net utility sales can reflect other customers, behind-the-meter supply, delivery-only arrangements, and imperfect matching between capacity and realized consumption (p. 31). Those qualifications are consequential. Even a precisely measured zero net sales change would not imply zero gross data-center use if other loads contracted. Activation-quarter timing and utilization ramp-up can further reduce measured exposure. Rejecting the 75% net-load scenario would reject its combined assumptions, rather than prove that physical utilization was below 75%.

The stronger mechanistic language on p. 31 moves from insignificant sales to a claim that the result weakens a simple procurement explanation and supports structural differences in data-center demand. A quantitative test would specify the sales increase predicted by each mechanism and compare it with an uncertainty interval. The 25% and 50% scenarios demonstrate that substantial demand alternatives can remain compatible with the sales estimate. Positive cost estimates and an insignificant sales estimate do not by themselves select a mechanism.

Table 6 adds two limitations. The cost sample contains only 22 utilities for the full period and 21 for the recent period, compared with 41 or 42 in the price and sales samples. The recent ratio coefficient is 1.769 (SE 0.967): its normal 95% interval is [−0.126, 3.664], with p = 0.067; a $t_{20}$ reference gives p = 0.082. It is a 10% result. The full-period ratio coefficient is 2.108 (SE 1.662), so the recent point estimate is actually smaller. A transition from insignificant to significant does not show that costs increased more strongly after 2022. A common-sample comparison, covariance, and a definition of which facilities are AI-dedicated would be needed for that claim.

Finally, cost per MWh is a ratio. If $C$ denotes total cost and $Q$ denotes sales, a first-order change satisfies $d(C/Q)=dC/Q-(C/Q^2)dQ$. An increase in the ratio can reflect total cost, the denominator, or both. Testing a procurement-versus-infrastructure explanation requires distinguishing the cost components, matching the samples and timing, and using their joint uncertainty. The separate published tables do not identify that decomposition.

# How Treatment Timing Determines Identification and Power

## The Initial Addition is Absorbed by Utility Fixed Effects

The preferred regression pools **post-anchor** synthetic-control gaps and includes utility fixed effects plus quarter-of-year fixed effects (Equation 21, pp. 17–19). Write cumulative capacity as

$$
D_{it}=A_{iT_i}+\sum_{s=T_i+1}^{t}A_{is},\qquad t\geq T_i.
$$

The first term is constant within utility throughout the regression sample. It is therefore exactly in the span of the utility fixed effects. After partialling out those fixed effects and the seasonal indicators, the residualized regressor is unchanged if the entire initial addition is removed. If every utility received only one addition, the cumulative-capacity regressor would be collinear with utility fixed effects and its slope would be unidentified.

Utilities with subsequent additions provide direct within-utility stock changes. A utility with one addition can still help estimate common seasonal effects in the joint regression, so its role need not vanish from every residualized calculation. However, its initial stock does not independently identify the capacity slope. The number of treated utilities and post-entry observations therefore overstates what is known about the number of independent, informative capacity changes.

An exact synthetic example in the code has four utilities, twelve post-entry quarters each, utility effects, and seasonal effects. Changing every utility's first-entry outcome effect by a different constant leaves the estimated capacity slope unchanged at 0.5. This establishes the algebraic limitation of the specification. It does not establish that first-entry effects actually differ in the observed data.

Multiplying the estimated slope by total added capacity, including initial projects, is justified if initial and later additions share the relevant constant marginal response. The paper explicitly assumes a linear additive stock effect. The consequence should accompany the interpretation: a fixed interconnection cost, a one-time rate adjustment, or an initial project effect can be absorbed into utility fixed effects while the displayed slope estimates the response to later increases. A small fitted slope can coexist with a substantial entry-level shift. A complete burden calculation would separately estimate initial entry and subsequent dose responses, or defend the restriction equating them.

## Delayed Responses and Exposure Support

The cumulative-stock model also makes the response to each addition immediate and persistent at a common rate. A facility that ramps electricity use gradually, a rate case completed several quarters later, and a transmission investment paid before activation can produce different timing. The number of post-entry quarters is at most 24 and is smaller for later cohorts. A historical coefficient can therefore average partial responses over unequal horizons. Its power for a delayed long-run effect is not the fixed-SE power calculated for the contemporaneous stock coefficient.

A credible design analysis would report project counts, first and subsequent additions, time since each addition, exposure ranges, and outcome availability by utility and developer. Event-time plots should state the number and identity of contributing utilities at each horizon. Otherwise, changes in the average plotted gap can combine within-utility dynamics with a changing set of observed cohorts. The retained plots provide descriptive paths; the tables do not provide the information needed to quantify that composition effect.

## MW and Ratio Specifications Impose Different Restrictions

The MW and ratio regressors are related through a utility-specific peak-demand denominator. Because that denominator varies across utilities, replacing MW with percentage-point exposure is not a common change of units. A constant MW slope imposes a common response per added MW. A constant ratio slope implies that a given MW addition has a larger effect at a smaller utility. With fixed effects and heterogeneous exposures, the specifications also distribute statistical influence differently.

The stronger ratio result therefore supports the relevance of relative scale under the fitted model, but it does not separately demonstrate the mechanism linking utility size to price incidence. The disagreement between the joint MW and ratio industrial-experience interactions should be investigated using common-support predictions, residualized treatment variation, and flexible interactions. Choosing a specification because its coefficient crosses a significance threshold would not resolve the economic restriction.

Heterogeneous responses also change what the pooled coefficient averages. Let $\widetilde D$ be capacity after projecting out the nuisance regressors. If the outcome gap obeys $R_{it}=X_{it}'\gamma+\tau_{it}D_{it}+\varepsilon_{it}$, the fitted slope decomposes algebraically as

$$
\widehat\beta=\sum_{it}\omega_{it}\tau_{it}
+\frac{\sum_{it}\widetilde D_{it}\varepsilon_{it}}{\sum_{it}\widetilde D_{it}^{2}},
\qquad
\omega_{it}=\frac{\widetilde D_{it}D_{it}}{\sum_{it}\widetilde D_{it}^{2}}.
$$

The weights sum to one, but some can be negative when positive capacity has a negative residual after adjustment. This is a representation for potentially time-varying level effects; it is not an estimate of the paper's actual weights or a claim that every heterogeneity model has negative utility-level weights. In a deliberately constructed extension of the synthetic example, all $\tau_{it}$ equal zero or one, yet concentrating positive effects on negatively weighted observations produces a negative pooled slope. The example demonstrates why unrestricted dynamic heterogeneity can defeat an average-effect interpretation. The empirical relevance requires the residualized design and defensible restrictions on how effects vary over time.

# Dependence, Donor Concentration, and Counterfactual Precision

## Cluster Counts and Reference Distributions

The reported standard errors already cluster by utility. Adding a generic within-utility design effect would double-count a dependence adjustment without evidence. The relevant unresolved issues are the reliability of the chosen cluster variance estimator, unequal leverage, and dependence across utility gaps. A nominal count of 41 clusters does not measure how evenly the identifying variation is distributed. Cluster influence diagnostics and appropriately justified bootstrap or jackknife inference can assess those issues (MacKinnon et al., 2023, Sections 4–7).

Using the rounded residential coefficient and SE, the normal p-value is 0.0986. A $t_{40}$ reference gives **0.1064**. The corresponding one-sided price upper bound moves only from $3.49 to $3.53/MWh. This is a useful contrast: the significance label is fragile, while the substantive uncertainty is nearly unchanged. The source does not identify enough implementation details to establish that $t_{40}$ is the correct reference distribution; this is a sensitivity calculation.

Rounding also matters near thresholds. If 0.261 and 0.158 were rounded to the nearest 0.001, feasible normal p-values range approximately from 0.0969 to 0.1003. For Table 3's MW estimate of 0.004 with SE 0.002, the analogous rounding range is much wider, from 0.0027 to 0.162. The printed single star is therefore not evidence of an arithmetic error merely because dividing the rounded numbers gives a two-sided normal p-value below 0.05. Exact estimates, variance estimates, reference distributions, and degrees of freedom should be supplied before adjudicating such discrepancies.

## What the Donor Tables Reveal

Appendix B reports six positive-weight donors at the median for both outcomes. The median largest residential donor weight is 0.341. The full distribution is more informative: **7 of 41 residential utilities** place more than half the weight on one donor, and the maximum is 0.666. The industrial count is **8 of 42**, with one additional utility exactly at 0.500; its maximum is 0.786. The largest residential pre-treatment RMSPE is $14.41/MWh, substantially above its $2.485 median. A good median fit does not establish uniform counterfactual quality.

![Largest donor weight for every residential treated utility, sorted in descending order. Each point represents one utility from Table B.7, with no customer or sales weighting. Seven of 41 points exceed 0.5. The figure describes concentration and does not estimate sampling uncertainty or cross-utility covariance.](../../03_Data_and_Code/Data_Center_Power/results/donor_concentration.png)

An effective donor count can be defined descriptively as $N_{\mathrm{eff}}=1/\sum_jw_j^2$. If the number of positive donors is $n$ and the largest weight is $m$, then

$$
\sum_jw_j^2\geq m^2+\frac{(1-m)^2}{n-1}.
$$

The right-hand side follows by distributing the remaining weight equally. For Orange & Rockland's residential synthetic control, $n=4$ and $m=0.666$, giving an effective donor count **no larger than 2.08**, despite four positive donors. Using each row's donor count and maximum weight, the median residential effective donor count is bounded between approximately **3.00 and 4.84**. The calculation treats the printed weights as exact; the full vector would identify the count more precisely. This quantity describes weight concentration. It is not the effective number of independent regression clusters, and a concentrated but valid donor can be informative.

## Shared Donors and Generated Counterfactuals

The published tables omit donor identities and full weight vectors, so cross-utility donor overlap cannot be calculated. Under a simple illustration in which primitive donor shocks are independent with common variance $\sigma_D^2$ and treated shocks are independent of them, two gap errors that share donors have covariance

$$
\operatorname{Cov}(e_i,e_k)=\sigma_D^2\sum_jw_{ij}w_{kj},\qquad i\neq k.
$$

The same donor shock appears in both synthetic counterfactuals. Clustering only by treated utility does not generally capture that cross-gap dependence. In the actual setting, shared wholesale markets, transmission networks, common shocks, and treated–donor overlap can further change the covariance. The simple expression demonstrates the mechanism; the paper's tables do not identify its actual magnitude or the direction of the resulting SE error.

The synthetic weights are estimated from sixteen pre-treatment quarters and then held fixed. Inference for a generated counterfactual should account for the fitting procedure and post-period prediction error under an explicit inferential framework. Standard residual-based clustering can capture some realized outcome variation, but it does not automatically validate the entire two-stage procedure. Synthetic-control uncertainty methods distinguish fitting uncertainty and out-of-sample prediction uncertainty, including simultaneous uncertainty with staggered adoption (Cattaneo et al., 2021; 2025). Re-estimating the weights inside an arbitrary bootstrap is not sufficient unless the resampling scheme respects the timing, dependence, and donor-selection process.

## Pre-Fit and Calendar Shocks

Pre-treatment RMSPE is an in-sample fit diagnostic. It is neither a confidence interval for the post-treatment counterfactual nor an equivalence test establishing sufficiently small trend violations. Fitting weights to the same sixteen quarters used to report RMSPE creates a reason to examine held-out pre-period prediction. A pre-trend nonrejection would itself require a power assessment and would not establish parallel counterfactual trends (Roth, 2022). The available diagnostics do not report a joint pre-trend covariance matrix that would support a full robust-trend sensitivity calculation.

Equation 21 uses quarter-of-year indicators. These absorb recurring seasonality, not a separate indicator for each calendar quarter. A common additive calendar shock can nevertheless cancel in the synthetic gap because donor weights sum to one. The remaining concern is unequal exposure: if a fuel-price shock has loading $\ell_i$ at the treated utility and $\ell_j$ at donor $j$, its contribution to the gap is $(\ell_i-\sum_jw_{ij}\ell_j)f_t$. Cumulative data-center expansion can be correlated with that residual shock. Calendar controls, market-specific exposure, and alternative donor restrictions can investigate this possibility without presuming that the original estimate is biased in a particular direction.

Donors are required to have no selected capacity additions throughout the treated utility's post-anchor horizon. This prevents a direct form of measured donor treatment, but it also conditions eligibility on future expansion histories. Planned projects, shared infrastructure investments, or differing load-growth expectations can remain relevant. The extent of such exposure requires project and utility data. It cannot be inferred solely from a donor's zero operating additions.

# Multiplicity, Selection, and Precision Sensitivity

## Explicit Families of Comparisons

Tables 1–7 vary outcomes, treatment scales, fixed effects, windows, developer groups, and operating characteristics. A complete multiplicity assessment requires knowing which claims were primary and which comparisons were exploratory. There is no basis for treating all coefficient entries as independent studies or imposing an arbitrary universal family after seeing the results.

Transparent sensitivity families are still useful. If the two preferred full-window price ratio slopes are one family, a two-test Bonferroni adjustment gives p = 0.00139 for industrial prices and p = 0.197 for residential prices. If the four coefficients in the joint ratio operating-characteristic model form a family, the adjusted baseline p-value is 0.0844 and the utilization interaction's is 0.360. If the three joint MW operating interactions form a family, the industrial-experience result remains strongly significant. These calculations require no independence between tests, but the choice of family remains an analytical scenario rather than a reconstructed analysis plan.

The implications are selective. Strong findings survive modest adjustments; marginal heterogeneity claims weaken. For the four-term ratio family, the utilization interaction's 80% MDE increases from 1.115 to 1.329 slope units. Correcting multiplicity changes detection thresholds and should therefore be included in prospective power calculations. It does not fix confounding, treatment measurement, or population transport.

## Magnitude and Sign Errors After Significance Selection

Repeatedly emphasizing significant results can select estimates that exaggerate small underlying effects. Under the same fixed-normal model, conditional sign-error probability is the chance that an estimate has the wrong sign given that it passes the two-sided test. Conditional magnitude exaggeration is the expected absolute significant estimate divided by the hypothesized true effect (Gelman and Carlin, 2014).

| Hypothetical True Residential Effect, $/MWh | Power at 5% | Wrong Sign Among Significant Results | Mean Magnitude / True Magnitude |
|---:|---:|---:|---:|
| 0.50 | 7.6% | 9.9% | 5.06 |
| 1.00 | 15.7% | 1.17% | 2.63 |
| 2.00 | 47.2% | 0.013% | 1.45 |
| 3.00 | 80.9% | 0.00010% | 1.12 |

For a true $1 effect, the average estimate among positive significant repetitions is about $2.63/MWh. This explains why a collection of weakly powered significant estimates can overstate magnitudes. The calculation does not establish that the paper selected its preferred model after seeing results, that its observed coefficient is biased by exactly this factor, or that its sign is wrong. It is a design warning for selective interpretations of the broader specification set. Both the significant positive results and the insignificant subgroup results require interval-based interpretation.

## Uncertainty in the Precision Input

All previous power calculations condition on the reported SE. They do not estimate the uncertainty of that SE. If the true repeated-sampling SE were 25% larger, power against a $2 residential effect would fall from 47.2% to 32.7%, the 80% MDE would rise from $2.97 to $3.71/MWh, and the observed one-sided upper bound would rise to $3.93/MWh. If it were 25% smaller, power would be 71.2% and the bound $3.06/MWh. These symmetric sensitivity directions avoid assuming that clustering or counterfactual construction necessarily understates uncertainty.

## Bias Can Dominate Additional Sample Size

Suppose the estimator's mean differs from the causal effect by an unknown bias $b$, with an externally justified bound $|b|\leq B$. A conservative one-sided normal upper bound is $\widehat\delta+z_{0.95}s+B$. This simple bounded-bias calculation is distinct from implementing a full robust difference-in-differences or synthetic-control procedure (Armstrong and Kolesár, 2018; Rambachan and Roth, 2023).

For imposed bias bounds of $0.50, $1, and $2/MWh, the observed upper bound becomes $3.99, $4.49, and $5.49/MWh. The $4 exclusion survives only if the allowed downward bias is less than about $0.509/MWh. These values are sensitivity thresholds, not estimates of actual bias.

Uniform reassurance is particularly demanding. A bias-adjusted bound adds $B$ to protect against downward bias, while an upward bias of $B$ can make it hardest to establish a small effect. Its worst-case power therefore depends on $\Delta-\delta-2B$. Under a hypothetical true effect of zero and $B=1$, a $2 harm margin lies exactly at that boundary: the worst-case rejection probability is 5%, however small the standard error becomes under the fixed model. Increasing precision cannot provide uniform 80% reassurance at this boundary without narrowing the permitted bias. This is why a larger panel alone cannot settle the causal interpretation.

# Reanalysis Needed for Stronger Claims

The next empirical work should target the inferential gaps that change the regulatory decision. It should preserve positive findings while testing their scope.

1. **Release the identifying variation.** Supply the utility-quarter panel, dated capacity additions, actual exposure denominators, donor eligibility, full weight vectors, and analysis code. Report how many utilities have subsequent additions and each utility's residualized exposure variation, partial leverage, and influence on the coefficient. Show balanced-horizon and common-support results.
2. **Separate entry, dose, and timing.** Estimate the initial entry response and subsequent additions with a clearly defined target. Compare immediate, delayed, and threshold responses. Report which effects are identified from observed support and which rely on common-slope restrictions. Include appropriate calendar and market controls while assessing how they change the estimand and precision.
3. **Estimate the required contrasts jointly.** Supply covariance matrices and direct tests for developers, customer classes, and time windows. Use a common sample where the scientific question requires a common population. Give cell counts and exposure support for the operating-characteristic combinations, and evaluate continuous or otherwise justified nonlinear alternatives to tercile splits.
4. **Reassess the complete inference procedure.** Examine cluster leverage, donor overlap, market dependence, and influential controls. Use a justified cluster correction or bootstrap, and a counterfactual prediction framework appropriate to the constructed gaps. Leave-one-utility and leave-one-donor analyses are sensitivity diagnostics; deleting an influential observation solely to obtain a preferred result would be inappropriate.
5. **Specify the harm margins before evaluating them.** Report one-sided upper bounds for regulatory price thresholds and simultaneous bounds when claims cover several subgroups. Translate them into household scenarios only with explicit consumption and tariff assumptions. Distinguish the customer-weighted target from utility- or exposure-weighted regression averages.
6. **Test quantitative mechanisms on aligned samples.** Reconcile rated capacity with realized load, operating dates, purchases, total sales, total costs, cost components, and rate recovery. Compare predicted sales effects under each proposed mechanism, using joint uncertainty and an explicitly justified time horizon.
7. **Simulate design power through the full estimation pipeline.** Choose a calibrated counterfactual process and effects independently of the observed preferred coefficient. Preserve treatment timing, unequal cluster sizes, donor reuse, serial and market dependence, and any pre-specified model-selection rule. Refit the synthetic controls and the final estimator in each repetition. Under zero, small positive, heterogeneous, delayed, and bias scenarios, report size, interval coverage, harm-exclusion power, and contrast power. Bootstrap variability around the observed data is not itself a causal power analysis without this data-generating model.

The decisive empirical distinction is between an estimated historical average and a defensible bound on future customer exposure. The paper supplies evidence of positive industrial price effects, positive residential effects in several specifications, and a strong MW-based industrial-experience interaction. Its preferred residential estimate also limits sufficiently large effects under its model. The available precision, subgroup comparisons, and post-entry design do not support a general assurance that cloud facilities or selected utility types impose no consequential household burden. Stronger siting and contracting conclusions require direct contrasts, supported exposure ranges, and uncertainty bounds tied to the price increase a regulator is prepared to accept.

# Mathematical Appendix

## Conditional Design Model

The calculations describe repeated estimates of a scalar target, measured in the units stated beside each table.

\begin{assumption}[Fixed-Normal Design Approximation]\label{ass:fixed-normal}
For each scenario, an unbiased estimate $\widehat\delta$ has distribution $N(\delta,s^2)$ with known fixed $s>0$. The target effect, test level, and comparison margin are specified independently of the realized estimate. The reported standard error supplies the numerical value of $s$ for the sensitivity calculation.
\end{assumption}

\noindent Under Assumption \ref{ass:fixed-normal}, the two-sided rejection probability follows by adding the normal tails outside $\pm z_{1-\alpha/2}s$. The exact positive MDE solves $\pi(\delta;s)=q$ for desired power $q$. The familiar $(z_{1-\alpha/2}+z_q)s$ formula is an excellent approximation at conventional power levels, but the program retains both tails and solves numerically. The harm-exclusion power follows by evaluating the probability of $\widehat\delta<\Delta-z_{1-\alpha}s$. For $\delta<\Delta$, power $q$ requires

$$
s\leq\frac{\Delta-\delta}{z_{1-\alpha}+z_q}.
$$

This is an algebraic consequence of the design model. It does not add a structural assumption about how sample size changes precision. The information ratios in the text additionally use the stated benchmark $I\propto1/s^2$.

Symmetric TOST rejects when both $\widehat\delta>-\Delta+z_{1-\alpha}s$ and $\widehat\delta<\Delta-z_{1-\alpha}s$. Its acceptance region is empty when $\Delta\leq z_{1-\alpha}s$. Otherwise its power is the normal probability between those two cutoffs. Confidence-bound inversion establishes the stated equivalence between the one-sided test and its upper bound. A $t_{G-1}$ reference is reported separately as a critical-value sensitivity; no noncentral-$t$ power model is imposed on the utility estimates.

## Sign and Magnitude Selection

For a positive hypothetical effect $\delta$, let $c=z_{1-\alpha/2}s$, $a=(c-\delta)/s$, and $b=(-c-\delta)/s$. Under Assumption \ref{ass:fixed-normal}, the positive and negative rejection probabilities are $p_+=1-\Phi(a)$ and $p_-=\Phi(b)$. Thus,

$$
\Pr(\widehat\delta<0\mid|\widehat\delta|>c)=\frac{p_-}{p_++p_-},
$$

and the conditional magnitude ratio is

$$
\frac{E[|\widehat\delta|\mid|\widehat\delta|>c]}{\delta}
=\frac{\delta(p_+-p_-)+s\{\phi(a)+\phi(b)\}}
{\delta(p_++p_-)}.
$$

Here $\phi$ is the standard-normal density. The numerator follows by integrating the first absolute moment over the two rejection tails. Numerical quadrature independently checks both expressions. These are conditional sampling characteristics for each hypothesized effect, with no posterior probability assigned to the observed coefficient.

## Donor Concentration Bounds

The donor weights are nonnegative and sum to one by the source's simplex constraint. For a known maximum $m$ and count $n$, the smallest squared-weight sum is $H_{\min}=m^2+(1-m)^2/(n-1)$. The largest value in the closure is $H_{\max}=km^2+(1-km)^2$, where $k=\lfloor1/m\rfloor$. The upper value concentrates as much weight as possible at $m$; any unused positive weights approach zero. Consequently,

$$
\frac{1}{H_{\max}}\leq N_{\mathrm{eff}}\leq\frac{1}{H_{\min}}.
$$

The median bounds are obtained by taking the median of the 41 lower and upper row bounds separately. They are valid ordering bounds on the median effective donor count. They do not require that one common vector of donor weights attain every endpoint, nor do they imply independence between donor outcomes.

## Bounded Bias and Uniform Power

\begin{assumption}[Bounded Bias Scenario]\label{ass:bounded-bias}
For each imposed bound $B\geq0$, $\widehat\delta=\delta+b+\varepsilon$, where $|b|\leq B$ and $\varepsilon\sim N(0,s^2)$ with fixed $s$. The bound $B$ is specified externally and is not estimated from the published coefficient.
\end{assumption}

\noindent Under Assumption \ref{ass:bounded-bias}, $U=\widehat\delta+z_{1-\alpha}s+B$ covers $\delta$ with probability at least $1-\alpha$. The least favorable bias for coverage is $b=-B$. The probability of establishing $U<\Delta$ is $\Phi((\Delta-\delta-b-B)/s-z_{1-\alpha})$. Minimizing over permitted biases selects $b=B$, giving

$$
\inf_{|b|\leq B}\Pr(U<\Delta)
=\Phi\left(\frac{\Delta-\delta-2B}{s}-z_{1-\alpha}\right).
$$

This distinguishes the bias direction that threatens coverage from the direction that makes a conservative bound least likely to establish reassurance. If $\Delta-\delta=2B$, the displayed power equals $\alpha$ for every positive $s$. The conclusion applies to this symmetric bounded-bias class; a narrower or one-sided substantive restriction can alter the result.

# Sources and Reproduction

- **Empirical source:** (Rana, Kaps, and Netessine, 2026), *The Cost of Intelligence: Impacts of AI Data Centers on US Electricity Prices*. Retained 42-page version; [SSRN metadata](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7580459). Design: pp. 17–20. Tables 1–7: pp. 22–31. Limitations: p. 32. Donor diagnostics: PDF pp. 40–42. The author's [research page](https://vishrutrana.com/) and SSRN search metadata were checked December 3, 2026; the calculations use the retained file rather than assuming that every online copy has identical contents.
- **Conditional sign and magnitude calculations:** (Gelman and Carlin, 2014), *Beyond Power Calculations: Assessing Type S (Sign) and Type M (Magnitude) Errors*, *Perspectives on Psychological Science*, 9(6), 641–651. [Published article](https://doi.org/10.1177/1745691614551642); [author manuscript](https://sites.stat.columbia.edu/gelman/research/published/retropower20.pdf). Introductory design discussion and definitions inspected. The present numerical scenarios are original calculations.
- **Cluster inference:** (MacKinnon, Nielsen, and Webb, 2023), *Cluster-Robust Inference: A Guide to Empirical Practice*, *Journal of Econometrics*, 232, 272–299. [Article](https://doi.org/10.1016/j.jeconom.2022.04.001); [institutional full text](https://pure.au.dk/ws/portalfiles/portal/391370322/1-s2.0-S0304407622000781-main.pdf). Supports the distinction between nominal cluster count, leverage, dependence, and inferential reliability.
- **Pre-trend interpretation:** (Roth, 2022), *Pretest with Caution: Event-Study Estimates after Testing for Parallel Trends*. [Author version](https://www.jonathandroth.com/assets/files/roth_pretrends_testing.pdf). (Rambachan and Roth, 2023), *A More Credible Approach to Parallel Trends*. [Article](https://doi.org/10.1093/restud/rdad018). The full robust-trend procedure was not run.
- **Synthetic-control uncertainty:** (Cattaneo, Feng, and Titiunik, 2021), *Prediction Intervals for Synthetic Control Methods*. [Author version](https://titiunik.github.io/files/publications/CattaneoFengTitiunik2021-JASA.pdf). (Cattaneo, Feng, Palomba, and Titiunik, 2025), *Uncertainty Quantification in Synthetic Controls with Staggered Treatment Adoption*. [Author version](https://titiunik.github.io/files/publications/CattaneoFengPalombaTitiunik2025-RESTAT.pdf). Linked for the required full-panel analysis; these procedures were not executed.
- **Bias-aware inference:** (Armstrong and Kolesár, 2018), *Optimal Inference in a Class of Regression Models*. [Author version](https://www.princeton.edu/~mkolesar/papers/optimal.pdf). The scalar bounded-bias illustration is derived explicitly above and is not presented as an implementation of the full method.
- **Panel power:** (Burlig, Preonas, and Woerman, 2020), *Panel Data and Experimental Design*. [Working-paper version](https://bfi.uchicago.edu/wp-content/uploads/BFI_WP_2019113.pdf). (Schochet, 2022), *Statistical Power for Estimating Treatment Effects Using Difference-in-Differences and Comparative Interrupted Time Series Estimators With Variation in Treatment Timing*. [Author version](https://arxiv.org/pdf/2102.06770v2). Their design-specific input requirements motivate the full-pipeline reanalysis described above.

The [code README](../../03_Data_and_Code/Data_Center_Power/README.md), input dictionaries, output tables, four original figures, and [verification record](../../03_Data_and_Code/Data_Center_Power/VERIFICATION.md) accompany this report. The [existing source catalog](../51_Modern_Power_and_Harm_Bounds/catalog.json) records the versions, local copies, rights, and selected reading scopes for the previously collected methods references. No raw utility-panel replication, causal identification test, author-intent assessment, or estimate of actual downstream household harm is claimed.
