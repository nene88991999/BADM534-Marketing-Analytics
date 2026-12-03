# Data Dictionary

## mHealth Input and Sample

Input: `../mHealth/data/food_entries.csv.gz`, verified against `../mHealth/manifest.json`. Only `Userid` and `Fancydate` are read. The cohort includes pseudonyms whose first four hexadecimal characters after the initial prefix represent an integer below 4096. Membership additionally requires an observed day before May 1, 2016. The retained dates are normalized to calendar days and duplicates are collapsed. No nutrient or weight values are used.

`mhealth_monthly.csv` has one row per month. `users` is the fixed roster; `logged_days` counts distinct user-days; `calendar_days` is users times days in that month; `users_without_logs` retains roster members without that month's entries. `logging_percent` is 100 times logged days divided by calendar days.

`mhealth_uncertainty.csv` has one row per uncertainty method. `estimate_pp`, `se_pp`, `ci_low_pp`, and `ci_high_pp` use percentage points. `p_value` is two-sided for zero mean change. `reference_df` is 339 for the approximate paired Student test and absent for the normal independent-day comparison. The latter intentionally omits dependence. `mhealth.json` records the source hash, roster rule, target, and interpretation.

## Synthetic Store Outcomes

`synthetic_store_customers.csv` retains repetition 0 at correlation 0.3. There are 40 stores, each with 20 customer rows. `store` identifies the assignment and shared-shock unit; `customer` is a within-store index. `assigned_promotion` is 0 or 1 and constant within store. `contribution_dollars` is synthetic net contribution for a customer, with Gaussian support allowing losses. Every potential treatment effect is zero.

`simulation.json` records seed 20261125, 4,000 experiments per correlation, 20 treated stores, mean contribution 100 dollars, marginal variance 800 dollars squared, correlations 0, 0.1, 0.3, and 0.5, and alpha 0.05. New stores and customers are drawn in each experiment; common underlying draws and assignments are retained across correlations. Equal store sizes make store- and customer-average point estimates identical.

## Simulation Results

`null_calibration.csv` has one row per correlation and method. `rejections` counts p-values below 0.05; `rejection_rate` divides by `repetitions`. `mc_ci_low` and `mc_ci_high` are 95% Wilson intervals for that fraction. Effect estimates, empirical effect standard deviations, mean reported standard errors, and theoretical effect standard deviations use dollars. `design_effect` is the theoretical variance ratio to the independent-customer benchmark, `1 + (customers_per_store - 1) * rho`.

`first_experiment.csv` retains repetition 0 at every correlation and method. It includes the effect, standard error, Welch reference degrees of freedom, p-value, and effect confidence interval. Those intervals concern one experiment; the Wilson intervals in `null_calibration.csv` concern the Monte Carlo rejection fraction. Neither is a prediction interval for an individual customer.

## Statistical-Claim Examples

- `pvalue_summary.csv`: stores, true effect in dollars/customer, experiment count, rejection counts/fractions, analytical power, estimate dispersion, interval coverage, and conditional second-experiment rejection counts. `pvalue_bins.csv` uses equal-width 0.05 bins. `pvalue_first.csv` retains first draws; `pvalue_setup.json` fixes seed, sample, distribution, and effect.
- `campaign_decision.csv`: hypothetical independent customer counts, purchase proportions, lift as a probability, approximate 95% interval, fixed dollar margin/contact cost, break-even lift, and contribution per treated customer. Multiply probability differences by 100 for percentage points.
- `test_portfolio.csv` and `portfolio_sensitivity.csv`: specified test counts or proportions, size, power, expected false/true rejections, and their ratio. These are expected-count calculations.
- `equivalence_claims.csv`: hypothetical independent-arm sufficient statistics, mean differences in seconds, pooled standard errors/degrees of freedom, zero-null p-values, 90% intervals, two one-sided equivalence p-values, and a one-sided upper-bound decision. Bounds are illustrative and prespecified at ±5 seconds.
- `data_center_estimates.csv`: rounded coefficients transcribed from Rana et al. Tables 2, 4, and 7, source pages, original standard errors, scaling, units, samples, and normal-approximation inference. The residential reference scales both coefficient and SE by `100 * 456 / 6804`; developer estimates remain in dollars/MWh per percentage point. The sales slope is quarterly MWh per added MW.
- `data_center_power.csv` and `data_center_power_curve.csv`: externally specified positive price effects and two-sided 5% rejection probabilities, holding the published scaled SE fixed. `mde80` is a sensitivity threshold, not an upper effect bound.
- `data_center_sales_targets.csv`: hypothetical utilization of 25% or 50% over a full 2,190-hour quarter without displacement; resulting MWh per MW and fixed-SE power.
- `data_center_reporting_checks.csv`: descriptive observed-price difference, estimated/residual shares, reference exposure, and directly reported developer-equality p-value. No covariance is inferred.
- `data_center_incidence_illustration.csv`: two synthetic monthly allocations with 1,000 equal-use households, the number affected, their additional dollar bill, total revenue, and mean dollars/MWh. Neither scenario is measured household incidence.

## Inverse-Power Outputs

- `andrews_inverse_power.csv`: source case, fixed reported SE, units, test size, target power, required positive departure, and departure in SE units. Residential reference scaling follows Table 2; four-owner and sales cases retain their own slope units.
- `andrews_precision_scenarios.csv`: assumed SE multiplier, resulting SE in USD/MWh, and 80% detection threshold. Multipliers are illustrative sensitivity inputs, with no claim that they correct the original clustered SE.
- `andrews_directional_power.csv`: synthetic two-restriction Wald test with estimator covariance diag(0.25, 4), both outcomes in USD/MWh. A unit-length direction and target power determine the radius and two effect components.
- `logic_extrapolation.csv`: normalized synthetic load, linear and threshold price responses in USD/MWh, and an indicator for the assumed historical support. The functions agree throughout [0, 1] by construction; no sample is fitted.
- `logic_cost_ratios.csv`: hypothetical one-period total cost in USD, sales in MWh, and their ratio. The inputs establish counterexamples to a general inference and measure no actual utility.

No random seed is needed for these deterministic exports. The independent joint-power simulation in the test suite uses seed 20261126 and 100,000 draws; it validates the Gaussian calculation, not the paper's empirical design.

## Institutional Counterexamples

All `institutional_*.csv` inputs are synthetic. `institutional_bills.csv` records monthly revenue in USD, sales in MWh, and 1,000 matched customer-months. Its derived price, mean use, and mean bill satisfy the same-denominator accounting identity. No tariff or causal effect is estimated.

`institutional_donors.csv` has one row per imposed utility: completed, cancelled after investment, or unexposed. Operating additions are MW; initial/later prices and project-related increases are USD/MWh. Donor weights 0.75 and 0.25 sum to one. `institutional_comparisons.csv` reports treated and donor changes and their difference in USD/MWh. The no-project changes are stipulated equal. These are two-period comparisons, separate from the published within-utility regression.

`institutional_recovery.csv` uses annual USD for the revenue requirement, collectible developer contribution, and reuse offset; annual residential MWh for sales; and unitless recovery/allocation fractions in [0,1]. The derived USD/MWh increase follows a stated allocation rule. Upfront capital expenditures are not substituted for annual costs.

## Calibration and Study-Transformation Outputs

- `pvalue_calibration.csv`: one row per hypothetical p-value/prior pair. `prior_nonzero` and `posterior_nonzero_upper` are probabilities; `bf10_upper` bounds the alternative-to-null density ratio. `increase_upper_pp` and `max_increase_pp` use percentage points. `maximizing_prior` is the optimizer of the sensitivity envelope, not a fitted prior. `pvalue_calibration.json` records the model, input grid, and scope.
- `electricity_household_translation.csv`: one row per imposed monthly use in kWh. Dollar bill changes equal USD/MWh times kWh divided by 1,000, under fixed use, uniform pass-through, and unchanged fixed charges. The USD 2 monthly margin is hypothetical. `share_of_observed_growth` uses the reported USD 43.26/MWh growth denominator. The normal upper bound preserves the existing utility-average estimand.
- `electricity_entry_transformations.csv`: two reported residential log-price ATT estimates, their clustered SEs, and `100 * (exp(ATT) - 1)`. These are transformed average log effects; they need not equal average individual percentage effects. The investor-owned row restricts treated utilities; the source retains all never-treated controls.
- `electricity_capacity_transformations.csv`: imposed positive baseline capacity in the source's kW units, a reported IHS coefficient, and exact percentage transformations for doubling. Interval columns transform the source's reported Anderson–Rubin endpoints monotonically at each fixed baseline. These are conditional fitted comparisons, not newly estimated data-center effects.
