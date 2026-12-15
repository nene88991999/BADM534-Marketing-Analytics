# Experiments and Incremental Value

By Nathan Yang

Session 09. M6. 170 minutes.

[PDF](S09_Experiments_and_Incremental_Value.pdf) | [LaTeX](S09_Experiments_and_Incremental_Value.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Define treatment, assignment, outcomes, and the estimand.
- Calculate assignment effects, uncertainty, and incremental contribution.
- Plan power, improve precision with prior information, and justify research allocation.
- Distinguish historical fit, identification, and evidence separating mechanisms.
- Compare customer exposure and the consequences of false alarms and missed harm.

## Related Materials

- [M6. Causal Effects and Marketing Experiments](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)
- [Statistical Inference and AI-Assisted Analysis](../03_Data_and_Code/Statistical_Inference/README.md)
- [Evidence Thresholds and the Costs of Error](../03_Data_and_Code/Evidence_Standards/README.md)
- [Recurring mHealth Examples](../03_Data_and_Code/mHealth/recurring_examples/README.md)
- [Human Calibration and Bias Restrictions](../01_Resources/31_Auxiliary_Data_and_Bias_Geometry/CALIBRATION_AND_ASSUMPTIONS.md)
- [Personalized pricing and public reassurance](../01_Resources/50_Chicago_Price_Theory_and_Moral_Justification/PERSONALIZED_PRICING_REASSURANCE.md)

[Midpoint activity: An Experiment That Can Answer the Decision](activities/S09.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Decision and conceptual comparison |
| 20–55 | 8–16 | Mechanism and evidence |
| 55–75 | 17–21 | Interpretation and competing explanations |
| 75–100 | 22–26 | An Experiment That Can Answer the Decision |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Application and substantive consequences |
| 140–170 | 37–45 | Justification, challenge, and decision |

## Slide 1: Experiments and Incremental Value

Marketing Analytics. By Nathan Yang.

## Slide 2: Assignment Creates the Comparison

Random assignment separates treatment choice from expected outcomes.

![Mixed seeds from one common bowl are distributed into two smaller bowls beside a small die.](assets/random_assignment.png)

**Image description:** Mixed seeds from one common bowl are distributed into two smaller bowls beside a small die.

Random assignment makes treatment independent of potential outcomes in expectation under the design. Realized groups can still differ, and valid inference must respect the unit of assignment and exposure.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: An Email-Campaign Decision

- Eligible customers receive either an email or no email.
- Measure purchases over a fixed response window.
- An effect informs the decision; its objective needs justification.

Assignment remains the denominator even when some customers do not open the email. Conditioning on opening selects a post-assignment group. The commercial estimand is contribution per assigned customer. Attribution, explanation, and prediction of a new intervention require distinct arguments. Accurate attribution alone supplies neither a worthy objective nor permission to pursue it. The design’s authority is conditional on its premises and confined to the comparison they support. M6 §6.1.1 and M9 §9.90.

Source: M6, Section 6.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 4: Potential Outcomes

For eligible customer $i$, define outcomes with and without assignment.

$$
\tau=\E[Y_i(1)-Y_i(0)]
$$

Each customer has one observed outcome under the realized assignment.

The average treatment effect concerns the specified eligible population and treatment implementation. The assignment design supplies the comparison needed to estimate the missing counterfactual mean.

Source: M6, Section 6.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 5: Assignment and Response Are Different Events

Conditioning on opening discards the original randomized comparison.

**Figure description:** Assignment precedes delivery, opening, and purchase. Prior engagement affects both opening and purchase.

[Editable TikZ](figures/S09_assignment.tex)

The assignment effect compares everyone assigned across groups. A comparison restricted to openers selects a response that can depend on engagement. Keep the assignment roster intact unless a different estimand and its identifying assumptions are explicit.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 6: Selection Creates an Alternative Explanation

Randomized assignment is distinct from engagement-driven email opening.

**Figure description:** A shared determinant can influence both treatment receipt and the outcome, creating a noncausal path. Random assignment removes that systematic selection path under the design.

[Editable TikZ](../06_Lecture_Notes/figures/M06_dag.tex)

Control variables should follow the causal structure and timing. Conditioning on a variable affected by treatment can change the estimand or introduce selection.

Source: M6, Section 6.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 7: Email Assignment and Purchase

| Assigned Group | Customers | Purchases | Rate |
| --- | --- | --- | --- |
| Email | 1,000 | 130 | 13% |
| Control | 1,000 | 100 | 10% |

Synthetic experiment. Each customer has one binary outcome.

The difference is three percentage points. Relative to a 10% control rate, that equals a 30% relative increase. The two descriptions use different denominators.

Source: M6, Section 6.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 8: An Assignment-Effect Estimate

Compare purchase rates across all assigned customers.

$$
\widehat\tau=\frac{130}{1000}-\frac{100}{1000}=0.03
$$

The estimated effect is three additional purchases per 100 assigned customers.

This is an intention-to-treat comparison under the stated randomized design. An opened-email comparison would use a different selected population.

Source: M6, Section 6.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 9: Sampling Uncertainty

Use an independent-group approximation for the synthetic binary outcomes.

$$
\widehat{\operatorname{SE}}=\sqrt{\frac{.13(.87)}{1000}+\frac{.10(.90)}{1000}}\approx .0143
$$

An approximate 95% interval is 0.21 to 5.79 percentage points.

The interval uses a large-sample normal approximation and independent customer assignments. It does not include systematic outcome measurement errors or interference.

Source: M6, Section 6.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 10: Contribution and Decision Uncertainty

- An extra purchase contributes 40 dollars.
- Delivery costs 0.50 dollars per assigned customer.
- Estimated incremental contribution is 0.70 dollars per customer.

The same transformation of the effect interval gives approximately -0.42 to 1.82 dollars. The calculation assumes no additional discount cost and fixed contribution per additional purchase.

Source: M6, Section 6.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 11: A Significant Campaign Can Lose Money

Hypothetical customer-level randomization; fixed margin and contact cost.

**Figure description:** The 95% lift interval lies above zero and below the campaign break-even threshold.

[Editable TikZ](../06_Lecture_Notes/figures/M06_significance_and_profit.tex)

One million independent customers per arm yield 100,000 control purchases and 101,000 treatment purchases. The pooled proportion test gives p=0.0187. A USD 40 incremental purchase margin and USD 0.10 contact cost imply a 0.25 pp break-even lift; the estimated 0.10 pp lift loses USD 0.06 per treated customer. The comparison omits future purchases, returns, and spillovers.

Source: M6 §§6.32–6.33. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 12: What Can a P-Value Add to Belief?

Hypothetical inputs; uniform null p-values and a nonincreasing predictive hazard.

- At p = 0.05, evidence can multiply prior odds by at most 2.46 under these conditions.
- Prior 20%: posterior ceiling 38%. Prior 50%: ceiling 71%.
- A nonzero-effect ceiling leaves profitability unresolved.

The bound conditions on a continuous p-value uniform under the null and requires a nonincreasing hazard for minus log(P) under the predictive alternative. The model and actual prior are specified before observing the result. These are restrictions, not automatic properties of all A/B tests. The values are hypothetical upper bounds, not fitted posterior probabilities. A prior of 90% gives a ceiling of 95.7%; the maximum possible increase across priors at p=0.05 is 22.09 percentage points. Campaign profitability requires effects relative to costs. For a separate hypothetical portfolio, 800 true nulls and 200 nonzero effects, size 5%, and power 80% give 40 false and 160 true rejections in expectation. Their 20% ratio is distinct from test size and from the probability that a particular claim is false. Selection and multiplicity require explicit procedures; the portfolio program varies the null fraction and power.

Source: M6 §6.32.1. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md | Sellke, Bayarri, and Berger (2001), §3.1.3. https://www2.stat.duke.edu/courses/Spring09/sta122/Labs/Lab6.pdf

## Slide 13: Power Begins with the Useful Effect

- Choose the smallest effect that could change the action.
- Use the expected outcome variance and assignment unit.
- Halving the target effect approximately quadruples sample size.

At baseline probability 0.10, a two-point effect, two-sided 5% level, and 80% power, a common-variance normal approximation gives 3,528 customers per arm.

Source: M6, Section 6.5, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 14: Price Increases the Test Could Miss

Data-center electricity study: assess sensitivity using the reported Table 2 estimate and standard error.

A true USD 2/MWh increase escapes detection in 52.8% of repetitions under the stated approximation.

**Figure description:** The power curve reaches 15.7% at USD 1/MWh, 47.2% at USD 2/MWh, and 80% around USD 2.97/MWh.

[Editable TikZ](../06_Lecture_Notes/figures/M06_data_center_power.tex)

Table 2 column 4 gives slope 0.261 and clustered SE 0.158. The reference exposure is 100(456/6804)=6.70194 pp, a ratio of reported means. Its scaled estimate is USD 1.749 and SE USD 1.059 per MWh. The one-sided 95% upper bound is USD 3.49. Normal-approximation sensitivity holds reported precision fixed; it does not replicate the synthetic-control estimator or prove the true effect is positive. Inverse power gives the economic scale of the test's information limit (Andrews, 1989). Failure to detect these specified increases cannot substantiate a claim of negligible costs.

Source: M6 §§6.33–6.34. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 15: The Table and Its Interpretation

- Table 4: the direct developer-difference test has p = 0.101.
- Table 7: sales of 291 MWh per added MW have SE = 493.
- The unexplained 96% requires its own causal decomposition.

Table 4 cloud slope is 0.158 (SE 0.160), with a one-sided 95% upper bound of 0.421 dollars/MWh per exposure pp. Significance in one subgroup and nonsignificance in another do not establish a difference. The sales interval includes a hypothetical full quarter at 50% utilization, or 1,095 MWh per MW. Page 3 assigns the residual price increase to named causes without estimating their contributions. Preserve the positive findings and acknowledged limitations while challenging these specific interpretations.

Source: M6 §§6.32–6.33. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 16: Which Departures Would the Test Detect?

- A true USD 2/MWh increase escapes detection in 52.8% of repetitions.
- Inverse power: USD 2.08/MWh for 50% detection; USD 2.97 for 80%.
- Weak sensitivity supplies no assurance that a consequential increase is absent.

Inverse-power functions identify departures from the null that attain a specified rejection probability (Andrews, 1989). These values use Table 2's fixed Gaussian/Wald approximation, a two-sided 5% test, and the published clustered SE scaled to the reference exposure. The realized one-sided 95% upper bound is separately USD 3.49/MWh. Power does not identify the true effect or the sole cause of nonrejection. Table 4's four-developer slope has separate units and SE: it needs 0.314 USD/MWh per exposure point for 50% detection and 0.448 for 80%. Do not interpret the pooled exposure as the subgroup mean. The complete program is andrews_inverse_power.py. In pricing investigations, valid controls that reduce precision raise the detectable effect; pooling and changes in the estimand require separate assessments (§6.46.4).

Source: M6 §6.34. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 17: A Joint Test Can Miss One Direction

Electricity-price comparisons: a synthetic joint test evaluates two departures measured in dollars per MWh.

Detection depends on the direction and covariance of the departures.

**Figure description:** In a synthetic joint Wald test, an 80% power boundary crosses the A axis at 1.55 and the B axis at 6.21 dollars/MWh. Independent estimator SEs are 0.50 and 2.00. The curve is a power boundary, not a confidence ellipse centered on an estimate.

[Editable TikZ](../06_Lecture_Notes/figures/M06_andrews_directional_power.tex)

The joint test has two restrictions and size 5%. Every point on the boundary gives 80% power under the fixed Gaussian covariance. Departures inside it have less power. Both outcomes use dollars/MWh; changing units requires transforming the covariance and the interpretation of a direction. The covariance is illustrative and does not reconstruct the unavailable developer-contrast covariance.

Source: M6 §6.34. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 18: Statistical Errors Have Human Consequences

The appropriate action depends on consequences and available alternatives.

**Figure description:** False alarms and missed harms lead to different burdens. Neither row receives an automatic moral priority.

[Editable TikZ](figures/S09_errors.tex)

A significance level controls a probability under a specified null. It does not determine the relative seriousness of waiting and acting. Identify the people affected, reversibility, and feasible interim responses before choosing an evidentiary threshold.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 19: The Consequences of Two Statistical Errors

Fix the null as absence of specified harm; act when the signal exceeds a threshold.

$$
R=(1-\pi)\alpha C_{FP}+\pi\beta C_{FN}
$$

Prevalence, conditional errors, and losses jointly determine expected loss per case.

Pi is the harmful share before observing a signal. Alpha is the false-positive rate in harmless cases; beta is missed harm under a specified harmful alternative. Costs are in comparable illustrative loss units, and correct decisions have zero loss. A significance level specifies alpha without specifying the other terms. This simplified decision model supplies no legal burden of proof. M6 §6.44 and the complete standard-library program retain the exact calculation.

Source: ../03_Data_and_Code/Evidence_Standards/README.md

## Slide 20: Fixed Evidence, Unequal Error Costs

Fixed signals and prevalence; only the action threshold changes.

**Figure description:** The expected-loss curve reaches its minimum at signal cutoff 0.601 with loss 0.408. The five-percent cutoff gives loss 0.767 and the one-percent cutoff 1.265. Ten percent of cases are harmful; signals are normal with means zero and two and unit variance.

[Editable TikZ](../06_Lecture_Notes/figures/M06_error_costs.tex)

Only the action threshold changes along the curve. The minimum accepts a 27.4 percent false-positive rate and misses 8.1 percent of harmful cases because missed harm is twenty times as costly. The result is conditional on this artificial population and loss specification; it is not a recommendation for a legal threshold. The plotted curve and labels come directly from the saved Python outputs. Ask who bears each mistake and whether the proposed action is reversible.

Source: ../03_Data_and_Code/Evidence_Standards/README.md

## Slide 21: Reverse the Costs and Reconsider the Action

- Keep the same signals and ten-percent harmful share.
- Mistaken intervention now costs 20; missed harm costs 1.
- The minimum-loss cutoff rises from 0.601 to 3.596.

Under reversed costs, expected loss is 0.936 for the five-percent rule, 0.243 for the one-percent rule, and 0.097 for the minimum-loss rule. An intervention with severe irreversible consequences can warrant a higher threshold. Opening an inquiry and imposing a severe sanction need different justification. A posterior probability of harm is distinct from a p-value. The complete program checks the analytic optimum against a separate grid. M6 §§6.44–6.45.

Source: ../03_Data_and_Code/Evidence_Standards/README.md

## Slide 22: An Experiment That Can Answer the Decision

- A team plans a test of a marketing intervention. It proposes the largest available sample, a conventional significance threshold, and a claim of no harm whenever the null is not rejected.
- What result would justify action, and what would justify reassurance?
- Discuss in a small group and give one reason for your initial judgment.

A team plans a test of a marketing intervention. It proposes the largest available sample, a conventional significance threshold, and a claim of no harm whenever the null is not rejected.

Source: [Midpoint activity](activities/S09.md). [M6 lecture notes](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)

## Slide 23: Evidence for the Comparison

- The customer burden has an economically relevant scale.
- Repeated observations can share customers or stores.
- A near-zero estimate can coexist with substantial uncertainty.

Identify what each statement supports before using it as a premise. Keep an observed fact, an illustrative condition, and a proposed interpretation distinct.

Source: [Midpoint activity](activities/S09.md). [M6 lecture notes](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)

## Slide 24: A Defensible Group Response

- Define a meaningful harmful effect before choosing the sample.
- Specify assignment, dependence, and the relevant power calculation.
- State what result could support a small-harm claim.

Develop one connected response: the decision, its supporting comparison, and the consequence of the chosen assumption. A diagram can expose the link that needs evidence.

Source: [Midpoint activity](activities/S09.md). [M6 lecture notes](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)

## Slide 25: The Strongest Challenge

- Which meaningful harms would often remain undetected?
- Does the outcome represent the burden in the public claim?
- Would interim protection require the same evidence as a final causal finding?

Give the competing argument its strongest plausible form. Explain why it would change the recommendation, and identify the premise that must be examined.

Source: [Midpoint activity](activities/S09.md). [M6 lecture notes](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)

## Slide 26: Reasons for the Revised Decision

- A power calculation asks about detection under specified alternatives.
- Nonrejection supplies no general bound on harm.
- A reassurance claim needs an appropriate outcome and a meaningful bound.

Prospective or inverse-power reasoning makes the effect size and probability of detection explicit (Andrews, 1989). The electricity example illustrates why weak evidence can leave important harm unexcluded. The result supports an assessment of the assurance’s warrant, not an automatic estimate of the true harm.

Source: [Midpoint activity](activities/S09.md). [M6 lecture notes](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)

## Slide 27: A Quiet Signal and an Approaching Storm

A quiet indicator can miss a consequential change.

![A watchkeeper studies a still pond while clouds gather beyond a ridge.](assets/missed_storm.png)

**Image description:** A watchkeeper studies a still pond while clouds gather beyond a ridge.

Detection depends on the indicator, noise, and the size of the change. The storm illustrates a consequential possibility that a quiet indicator could miss. Assess its plausibility and cost using the evidence. A nonsignificant result alone establishes neither safety nor harm.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 28: A Cancelled Project Can Affect the Control Group

Phantom data centers: a project may be cancelled after a utility has committed to infrastructure.

Operating capacity and project-related cost exposure have different timelines.

**Figure description:** A possible sequence links a request, investment, cancellation, and allowed recovery. A synthetic completed-project increase of ten dollars per MWh minus a six-dollar weighted donor increase leaves a four-dollar gap.

[Editable TikZ](../06_Lecture_Notes/figures/M06_institutional_exposure.tex)

The paper anchors treatment to operating capacity and excludes donors with specified operating additions, leaving earlier commitments, cancellations, and cost recovery outside that screen. In the synthetic example, a cancelled-project donor has zero operating additions and an eight-dollar increase, receiving weight 0.75; an unexposed donor receives 0.25. With common baseline prices and no other changes, the comparison demonstrates a possible identification failure. Assessing actual bias also requires the timing of costs, which may precede the fitting window or follow the outcome window. M6 §6.35 provides institutional_exposure.py in full.

Source: M6 §6.35. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 29: Fixed and Adaptive Research Designs

- Known features and variances determine information at each profile.
- A fixed allocation attains the leading minimum cost at high accuracy in the linear model.
- Learning unknown bias or correction weights consumes human evidence.

Theorem 1 concerns worst-case coefficient MSE under the stated linear Gaussian model, with known response and bias dictionaries and constant source costs. It does not rule out lower-order finite-accuracy differences. Nonlinear response models can make information depend on unknown coefficients. The paper separately treats pilot estimation of noise variances while preserving known feature dictionaries. Compare this target with adaptive campaign profit and causal effects on purchases; M6 Section 6.28 supplies the interpretation. A finite-sample prediction-powered mean-estimation result can favor human-only estimation even when tuning has an asymptotic efficiency guarantee (Mani et al., 2026). This concerns a different estimator and information structure. M7 Section 7.37.4 gives a separate exact pilot-cost example. Revenue earned during learning also changes the objective.

Source: (Jasin et al., 2026). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7734298 [Finite-sample qualification](https://proceedings.mlr.press/v306/mani26b.html).

## Slide 30: Implementation Checks

- Reconcile assigned counts and intended allocation.
- Check missing outcomes and tracking by assignment.
- Preserve the planned outcome horizon.
- Investigate exclusions that depend on treatment response.

A randomization protocol does not prevent differential tracking failures. Sample-ratio discrepancies can reveal implementation problems. Chance covariate imbalance alone does not invalidate a correctly implemented randomization.

Source: M6, Section 6.6, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 31: Prior Outcomes and Precision

Adjust the outcome using a pre-treatment measure $X$.

$$
Y_i^{\mathrm{adj}}=Y_i-\theta(X_i-\bar X)
$$

A predictive baseline can reduce residual variation while preserving the assignment comparison.

CUPED uses a pre-treatment covariate and an appropriately specified adjustment. The variance reduction does not create treatment variation or repair selection into treatment.

Source: M6, Section 6.15, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 32: mHealth Baseline Activity Improves Precision

Planning calculation uses historical user-level variance and a five-point target.

**Figure description:** The detectable-change curves compare unadjusted and prior-period-adjusted logging outcomes. The indicated sample sizes are 788 and 397 independent users per arm under the stated approximation.

[Editable TikZ](../06_Lecture_Notes/figures/M06_cuped_precision.tex)

These are power-planning implications of observed historical variances, not a realized intervention effect. The future population, outcome process, and assignment need to match the planning conditions.

Source: M6, Section 6.15, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 33: Interference and Assignment Units

- Customers can share offers or affect one another.
- Stores can divert purchases from nearby locations.
- The assignment unit should reflect the likely spillovers.

If one treated store gains by taking business from a comparison store, the store-level difference can exceed the chain-wide gain. Cluster assignment changes both interpretation and precision.

Source: M6, Section 6.10, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 34: Assign Stores, Observe Customers

Synthetic promotion: balanced store assignment and equal store sizes.

**Figure description:** Twenty stores receive a promotion and twenty receive control. Each store has twenty customer outcomes with a shared store shock. Comparing store means preserves the equal-weight customer contrast.

[Editable TikZ](../06_Lecture_Notes/figures/M06_store_assignment.tex)

The effect is zero for every customer. Store shocks are independent across stores, and individual shocks are independent within and across stores conditional on the store shock. Mean net contribution is 100 dollars and marginal variance is 800 dollars squared. Equal customer counts make store and customer point estimates identical. The number of independent stores determines the contribution of shared shocks to uncertainty.

Source: M6 §6.30. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 35: A Zero-Effect Promotion

| Calculation | Estimate (Dollars) | p-Value |
| --- | --- | --- |
| Customer Rows | 4.334 | 0.0287 |
| Store Means | 4.334 | 0.3446 |

First simulated experiment; within-store correlation 0.3; true effect zero.

This is repetition zero from seed 20261125, retained without selecting a favorable result. Both are two-sided Welch calculations, with observation units differing. Customer-row inference permits unequal arm variances but omits within-store covariance. The store-mean standard error is 4.524 dollars, compared with 1.977 dollars for customer rows. A single experiment motivates evaluating the full procedure under repeated known-null experiments.

Source: M6 §6.30. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 36: Dependence Changes False Discoveries

Store means retain rejection rates near the nominal 5% level in this simulation.

**Figure description:** Across four correlations, customer-row rejection rates rise from 5.2% to 55.0%. Store-mean rates remain between 4.7% and 4.975%. Bars show Monte Carlo Wilson intervals.

[Editable TikZ](../06_Lecture_Notes/figures/M06_null_calibration.tex)

Each correlation uses 4,000 newly generated experiments, 40 stores, 20 customers per store, balanced assignment, and one prespecified test. The true effect is zero. At correlation 0.3, 1,796 customer-row tests reject compared with 188 store-mean tests. The theoretical variance ratio to independent customer sampling is 1+(m-1)rho, equal to 6.7 here. Gaussian shocks, equal sizes, complete outcomes, and independent stores define the simulation. The Wilson bars measure Monte Carlo uncertainty, not effect uncertainty or customer spread.

Source: M6 §6.30. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 37: A Treatment Arm Needs a Defensible Design

- Random assignment identifies a comparison.
- The content of each treatment still affects the customers who receive it.
- Include customer outcomes, refusal, and stopping conditions.

Randomization does not establish that a deceptive or harmful interface is acceptable. Separate analytical identification from the substantive and regulatory evaluation of each proposed treatment.

Source: ETHICS_AND_REGULATION.md, M6.

## Slide 38: Follow Purchases Through Returns

- Pressure and self-assurance can produce different purchase and return patterns.
- Prespecify the eligible population and both outcome horizons.
- For cancellation, measure intent, completion, and subsequent charges.

The verified abstract of the randomized online-retailing study reports stronger purchase responses alongside more returns under pressure nudges. Its full text remains unavailable in the collection. The directional result motivates balanced outcomes; exact effects and implementation details require the complete paper. A cancellation study should define eligibility at the initial request and compare lawful designs. See M6 Section 6.20.

Source: https://doi.org/10.1177/00222437231180494

## Slide 39: Correct Estimation and Unequal Exposure

| Synthetic Allocation | Revenue Effect | H Expected Loss |
| --- | --- | --- |
| L: 1/4; H: 3/4 | USD 2.0833 | USD 6.0313 |
| L: 1/2; H: 1/2 | USD 2.0833 | USD 4.0208 |

Dollars per eligible person for the effect; per H member for loss. One purchase opportunity.

M6 §6.37 uses the synthetic uniform-valuation population from M9 §9.17. Randomization is within group. The unequal allocation produces a naive pooled effect of USD 3.5985; stratification or inverse-probability weighting recovers USD 2.0833. H loss is relative to always receiving control. Expected population lost purchase shares are 7.5% and 5%. These assignment probabilities are invented and do not describe the published field validation (Dubé and Misra, 2021).

Source: ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 40: Who Ought to Bear Experimental Risk?

- Specify the learning objective, exposure, and relevant alternatives.
- Compare a disclosed pilot, charge limits, compensation, and deployment.
- Assignment supports inference; each imposed burden needs reasons.

Expected loss helps describe exposure. Scanlonian justification requires a principle and reasons, including the purpose and value of learning and the interests of those who bear costs. Ex ante and ex post contractualism differ; a small probability alone does not establish acceptability. Suikkanen (2019) proposes one synthesis. Even exact measurement of the revenue contrast leaves reasons concerning the objective and exposure unresolved. M9 §§9.34.3–9.34.5 compares instrumentally rational conduct with reasonable principles across pricing and public reassurance. The price-experiment comparison in M6 §6.60 evaluates testing against realistic deployment alternatives. Meyer (2015, pp. 329–331) expressly denies blanket permission for corporate experiments and calls for responding to findings. Teachout (2026, printed pp. 178–187) emphasizes authority and unequal burdens. Disclosure can change behavior and participation, so define the resulting estimand. Calo (2013, pp. 101–102) proposes consumer research review as an institutional alternative; its authority and independence need evaluation.

Source: https://doi.org/10.1007/s10892-019-09282-6 ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md [Pricing research review](../01_Resources/50_Chicago_Price_Theory_and_Moral_Justification/UNJUST_PRICES.md)

## Slide 41: Equal Historical Fit, Different Price Effects

Synthetic price targeting: each customer group has historically encountered only one of two prices.

Identical observed cells; assigning a common price gives different effects.

**Figure description:** Left: group A buys with probability 80% at $10 and group B with probability 40% at $20. Both groups have weight one half. Right: the price-response model changes from 80% to 40%; the selection model remains at 60%.

[Editable TikZ](../06_Lecture_Notes/figures/M06_compatible_price_models.tex)

Both synthetic models reproduce the complete historical joint law of group, price, and purchase, with each group receiving only one price. One model makes response depend on price and the other on group, so they disagree when everyone is assigned USD 10 or USD 20. Population, product, disclosure, availability, and each response rule remain fixed in that intervention. More observations from the same historical support leave the unobserved group-price cells unresolved. The lines join only the two allowed prices.

Source: M6 §6.38. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 42: Which Observation Would Distinguish the Models?

- Randomize both prices within both groups.
- At USD 20, group A purchases with probability 0.4 or 0.8.
- Check implementation, uncertainty, and customer exposure.
- A welfare conclusion still needs valuation premises.

The probabilities are imposed population predictions, not estimates. Within-group randomization creates comparisons absent from the historical data. An assumption restricting demand could also select a conclusion, whose scope would then depend on that restriction. Define the intervention before seeking identification. A disclosure or availability change would alter the comparison.

Source: M6 §6.38. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 43: Which Null Supports Reassurance?

- A zero-effect test asks whether the estimate distinguishes an effect from zero.
- A harm-margin test asks whether the data exclude a specified increase.
- Choose the outcome, population, horizon, and meaningful margin before interpreting the result.

A household assurance concerns a burden that matters to the affected person. Under the fixed-SE Gaussian approximation, the one-sided test has null theta at least delta and alternative theta below delta. Nonrejection of theta equal to zero supplies no rejection of this different null. The margin is a substantive premise, with its units and justification stated explicitly. The preferred residential coefficient is positive and meets the paper's 10% convention; the criticism concerns the unsupported move from nonrejection at 5% to harmlessness. M6 §6.47. The personalized-pricing case provides a second application: validation of purchasing predictions leaves demand-model welfare and public permission to be assessed separately. The reported incremental-profit test in the accepted manuscript has p = .069 (Dubé and Misra, 2023, §4.5.1). This is neither an equivalence result nor a magnitude. Preserve the comparator and inspect uncertainty in the policy difference. M6 §6.60.1 and M9 §9.14.2.

Source: ../01_Resources/51_Modern_Power_and_Harm_Bounds/README.md

## Slide 44: Different Questions Have Different Rejection Regions

Data-center electricity study: compare detecting a price effect with excluding a specified harmful increase.

Fixed Gaussian SE: USD 1.059/MWh; 5% tests; illustrative margin USD 2/MWh.

**Figure description:** The horizontal axis is a possible residential reference estimate in USD/MWh. The two-sided zero-null test rejects outside plus or minus 2.075. The positive-margin test rejects when the estimate is below 0.258. The observed 1.749 estimate falls outside both rejection regions.

[Editable TikZ](../06_Lecture_Notes/figures/M06_null_and_harm_regions.tex)

Both regions use the same fixed reported uncertainty. The zero-null test detects values far enough from zero. Evidence excluding an increase of two dollars per MWh instead requires a sufficiently low estimate. The point estimate of 1.749 satisfies neither rejection condition. This distinguishes tests of different hypotheses without changing the data. The reference exposure is 100 times 456/6804, a ratio of reported means. M6 §§6.47–6.49.

Source: ../01_Resources/51_Modern_Power_and_Harm_Bounds/README.md

## Slide 45: Experiment Discussion

- Would a conversion gain cover the campaign cost?
- What changes if only email openers enter the analysis?
- Which customer outcome could reverse the rollout decision?

Contribution uncertainty remains consequential even with a positive purchase effect. Returns, satisfaction, and service burden can alter the decision. The outcome set should reflect the intervention.

Source: M6, Section 6.11, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md
