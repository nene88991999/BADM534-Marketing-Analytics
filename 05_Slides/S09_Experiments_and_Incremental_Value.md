# Experiments and Incremental Value

By Nathan Yang

Session 09. M6. 170 minutes.

[PDF](S09_Experiments_and_Incremental_Value.pdf) | [LaTeX](S09_Experiments_and_Incremental_Value.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Define a treatment, assignment unit, outcome, and estimand.
- Calculate an intention-to-treat effect, uncertainty, and contribution.
- Plan power and use prior outcomes to improve precision.
- Explain the information conditions supporting a fixed research allocation.
- Separate correct weighting of a pricing experiment from a justified allocation of customer exposure.
- Distinguish historical model fit from identification and specify evidence that separates competing mechanisms.
- Compare Type I and Type II errors under explicit, asymmetric loss specifications.

## Related Materials

- [M6 lecture notes](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)
- [Runnable small examples](../03_Data_and_Code/Lecture_Examples/session_examples.py)
- [mHealth experiment planning](../03_Data_and_Code/mHealth/recurring_examples/m06.py)
- [Ethics and regulation](../06_Lecture_Notes/ETHICS_AND_REGULATION.md)
- [AI workflow calculations](../03_Data_and_Code/AI_Workflows/README.md)
- [Consumer Agency Literature and Clustering](../03_Data_and_Code/Consumer_Agency_Literature/README.md)
- [AI Experimentation and Pricing](../01_Resources/16_AI_Experimentation_and_Pricing/README.md)
- [Human and Synthetic Evidence](../03_Data_and_Code/Auxiliary_Data/README.md)
- [Auxiliary Data: Optional Practice](../07_Labs/Auxiliary_Data/README.md)
- [Agent Workflow Evaluation and Practice](../07_Labs/Agent_Workflows/README.md)
- [Statistical Inference: Code and Results](../03_Data_and_Code/Statistical_Inference/README.md)
- [Statistical Evidence: Optional Practice](../07_Labs/Statistical_Inference/README.md)
- [Coding Workflows: Published Evidence](../01_Resources/40_Econometric_Coding_Workflows/README.md)
- [Coding Workflows: Python and Checks](../03_Data_and_Code/Agent_Workflows/README.md)
- ../01_Resources/41_Statistical_Claims_and_Decisions/README.md
- [Pricing, Individual Reasons, and Antitrust Practice](../07_Labs/Scanlon_Pricing/README.md)
- [Analytical Arguments: Python and Results](../03_Data_and_Code/Analytical_Arguments/README.md)
- [Five-Step Argument Practice](../07_Labs/Philosophical_Arguments/README.md)
- ../07_Labs/AI_Augmented_Learning/README.md
- [Evidence Standards and Optional Practice](../07_Labs/Evidence_Standards/README.md)
- [Modern Power and Harm Bounds](../01_Resources/51_Modern_Power_and_Harm_Bounds/README.md)

## Slide 1: Experiments and Incremental Value

Marketing Analytics. By Nathan Yang.

## Slide 2: Comparable Markets Receive Different Assignments

![A merchant sends packages across two separate bridges to comparable villages. Distinct pennants represent treatment assignments.](assets/experiment_bridges.png)

A merchant sends packages across two separate bridges to comparable villages. Distinct pennants represent treatment assignments.

Random assignment balances potential outcomes in expectation. The comparison still requires well-defined outcomes, complete measurement, and an appropriate unit of assignment.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: An Email-Campaign Decision

- Eligible customers receive either an email or no email.
- Measure purchases over a fixed response window.
- The decision concerns contribution per assigned customer.

Assignment remains the denominator even when some customers do not open the email. Conditioning on opening selects a post-assignment group.

Source: M6, Section 6.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 4: Potential Outcomes

For eligible customer $i$, define outcomes with and without assignment.

$$
\tau=\E[Y_i(1)-Y_i(0)]
$$

Each customer has one observed outcome under the realized assignment.

The average treatment effect concerns the specified eligible population and treatment implementation. The assignment design supplies the comparison needed to estimate the missing counterfactual mean.

Source: M6, Section 6.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 5: Selection Creates an Alternative Explanation

Randomized assignment is distinct from engagement-driven email opening.

**Figure description:** A shared determinant can influence both treatment receipt and the outcome, creating a noncausal path. Random assignment removes that systematic selection path under the design.

[Editable TikZ](../06_Lecture_Notes/figures/M06_dag.tex)

Control variables should follow the causal structure and timing. Conditioning on a variable affected by treatment can change the estimand or introduce selection.

Source: M6, Section 6.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 6: Email Assignment and Purchase

| Assigned Group | Customers | Purchases | Rate |
| --- | --- | --- | --- |
| Email | 1,000 | 130 | 13% |
| Control | 1,000 | 100 | 10% |

Synthetic experiment. Each customer has one binary outcome.

The difference is three percentage points. Relative to a 10% control rate, that equals a 30% relative increase. The two descriptions use different denominators.

Source: M6, Section 6.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 7: An Assignment-Effect Estimate

Compare purchase rates across all assigned customers.

$$
\widehat\tau=\frac{130}{1000}-\frac{100}{1000}=0.03
$$

The estimated effect is three additional purchases per 100 assigned customers.

This is an intention-to-treat comparison under the stated randomized design. An opened-email comparison would use a different selected population.

Source: M6, Section 6.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 8: Sampling Uncertainty

Use an independent-group approximation for the synthetic binary outcomes.

$$
\widehat{\operatorname{SE}}=\sqrt{\frac{.13(.87)}{1000}+\frac{.10(.90)}{1000}}\approx .0143
$$

An approximate 95% interval is 0.21 to 5.79 percentage points.

The interval uses a large-sample normal approximation and independent customer assignments. It does not include systematic outcome measurement errors or interference.

Source: M6, Section 6.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 9: Contribution and Decision Uncertainty

- An extra purchase contributes 40 dollars.
- Delivery costs 0.50 dollars per assigned customer.
- Estimated incremental contribution is 0.70 dollars per customer.

The same transformation of the effect interval gives approximately -0.42 to 1.82 dollars. The calculation assumes no additional discount cost and fixed contribution per additional purchase.

Source: M6, Section 6.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 10: A Significant Campaign Can Lose Money

Hypothetical customer-level randomization; fixed margin and contact cost.

**Figure description:** The 95% lift interval lies above zero and below the campaign break-even threshold.

[Editable TikZ](../06_Lecture_Notes/figures/M06_significance_and_profit.tex)

One million independent customers per arm yield 100,000 control purchases and 101,000 treatment purchases. The pooled proportion test gives p=0.0187. A USD 40 incremental purchase margin and USD 0.10 contact cost imply a 0.25 pp break-even lift; the estimated 0.10 pp lift loses USD 0.06 per treated customer. The comparison omits future purchases, returns, and spillovers.

Source: M6 §§6.32–6.33. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 11: False Positives Need the Right Denominator

- Suppose 800 true nulls and 200 nonzero effects are tested.
- Size 5% and power 80% imply 40 false and 160 true rejections in expectation.
- False rejections are 20% of expected rejections.

These are hypothetical prespecified tests. The ratio of expected counts differs from size conditional on a true null. It is not automatically the expected realized false-discovery proportion or the probability that a particular claim is false. Selection and multiplicity require explicit procedures. The program varies the null fraction and power.

Source: M6 §§6.32–6.33. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 12: The Experiment Calculation

Reproduce the effect and its contribution implication.

```python
from math import sqrt
p1, p0, n = 0.13, 0.10, 1000
effect = p1 - p0
se = sqrt(p1*(1-p1)/n + p0*(1-p0)/n)
interval = (effect - 1.96*se, effect + 1.96*se)
profit = 40 * effect - 0.50
assert round(profit, 2) == 0.70
```

The point estimate is positive while the contribution interval includes losses.

If treatment changes basket size, returns, or margins, purchase incidence alone no longer gives the contribution effect. Measuring contribution directly can better match the decision.

Source: M6, Section 6.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 13: Power Begins with the Useful Effect

- Choose the smallest effect that could change the action.
- Use the expected outcome variance and assignment unit.
- Halving the target effect approximately quadruples sample size.

At baseline probability 0.10, a two-point effect, two-sided 5% level, and 80% power, a common-variance normal approximation gives 3,528 customers per arm.

Source: M6, Section 6.5, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 14: Price Increases the Test Could Miss

A true USD 2/MWh increase escapes detection in 52.8% of repetitions under the stated approximation.

**Figure description:** The power curve reaches 15.7% at USD 1/MWh, 47.2% at USD 2/MWh, and 80% around USD 2.97/MWh.

[Editable TikZ](../06_Lecture_Notes/figures/M06_data_center_power.tex)

Table 2 column 4 gives slope 0.261 and clustered SE 0.158. The reference exposure is 100(456/6804)=6.70194 pp, a ratio of reported means. Its scaled estimate is USD 1.749 and SE USD 1.059 per MWh. The one-sided 95% upper bound is USD 3.49. Normal-approximation sensitivity holds reported precision fixed; it does not replicate the synthetic-control estimator or prove the true effect is positive. Inverse power gives the economic scale of the test's information limit (Andrews, 1989). Failure to detect these specified increases cannot substantiate a claim of negligible costs.

Source: M6 §§6.33–6.34. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 15: Check the Interpretation Against the Table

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

Detection depends on the direction and covariance of the departures.

**Figure description:** In a synthetic joint Wald test, an 80% power boundary crosses the A axis at 1.55 and the B axis at 6.21 dollars/MWh. Independent estimator SEs are 0.50 and 2.00. The curve is a power boundary, not a confidence ellipse centered on an estimate.

[Editable TikZ](../06_Lecture_Notes/figures/M06_andrews_directional_power.tex)

The joint test has two restrictions and size 5%. Every point on the boundary gives 80% power under the fixed Gaussian covariance. Departures inside it have less power. Both outcomes use dollars/MWh; changing units requires transforming the covariance and the interpretation of a direction. The covariance is illustrative and does not reconstruct the unavailable developer-contrast covariance.

Source: M6 §6.34. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 18: The Consequences of Two Statistical Errors

Fix the null as absence of specified harm; act when the signal exceeds a threshold.

$$
R=(1-\pi)\alpha C_{FP}+\pi\beta C_{FN}
$$

Prevalence, conditional errors, and losses jointly determine expected loss per case.

Pi is the harmful share before observing a signal. Alpha is the false-positive rate in harmless cases; beta is missed harm under a specified harmful alternative. Costs are in comparable illustrative loss units, and correct decisions have zero loss. A significance level specifies alpha without specifying the other terms. This simplified decision model supplies no legal burden of proof. M6 §6.44 and the complete standard-library program retain the exact calculation.

Source: ../03_Data_and_Code/Evidence_Standards/README.md

## Slide 19: Fixed Evidence, Unequal Error Costs

Fixed signals and prevalence; only the action threshold changes.

**Figure description:** The expected-loss curve reaches its minimum at signal cutoff 0.601 with loss 0.408. The five-percent cutoff gives loss 0.767 and the one-percent cutoff 1.265. Ten percent of cases are harmful; signals are normal with means zero and two and unit variance.

[Editable TikZ](../06_Lecture_Notes/figures/M06_error_costs.tex)

Only the action threshold changes along the curve. The minimum accepts a 27.4 percent false-positive rate and misses 8.1 percent of harmful cases because missed harm is twenty times as costly. The result is conditional on this artificial population and loss specification; it is not a recommendation for a legal threshold. The plotted curve and labels come directly from the saved Python outputs. Ask who bears each mistake and whether the proposed action is reversible.

Source: ../03_Data_and_Code/Evidence_Standards/README.md

## Slide 20: Reverse the Costs and Reconsider the Action

- Keep the same signals and ten-percent harmful share.
- Mistaken intervention now costs 20; missed harm costs 1.
- The minimum-loss cutoff rises from 0.601 to 3.596.

Under reversed costs, expected loss is 0.936 for the five-percent rule, 0.243 for the one-percent rule, and 0.097 for the minimum-loss rule. An intervention with severe irreversible consequences can warrant a higher threshold. Opening an inquiry and imposing a severe sanction need different justification. A posterior probability of harm is distinct from a p-value. The complete program checks the analytic optimum against a separate grid. M6 §§6.44–6.45.

Source: ../03_Data_and_Code/Evidence_Standards/README.md

## Slide 21: A Cancelled Project Can Affect the Control Group

Operating capacity and project-related cost exposure have different timelines.

**Figure description:** A possible sequence links a request, investment, cancellation, and allowed recovery. A synthetic completed-project increase of ten dollars per MWh minus a six-dollar weighted donor increase leaves a four-dollar gap.

[Editable TikZ](../06_Lecture_Notes/figures/M06_institutional_exposure.tex)

The paper anchors treatment to operating capacity and excludes donors with specified operating additions, leaving earlier commitments, cancellations, and cost recovery outside that screen. In the synthetic example, a cancelled-project donor has zero operating additions and an eight-dollar increase, receiving weight 0.75; an unexposed donor receives 0.25. With common baseline prices and no other changes, the comparison demonstrates a possible identification failure. Assessing actual bias also requires the timing of costs, which may precede the fitting window or follow the outcome window. M6 §6.35 provides institutional_exposure.py in full.

Source: M6 §6.35. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 22: Fixed and Adaptive Research Designs

- Known features and variances determine information at each profile.
- A fixed allocation attains the leading minimum cost at high accuracy in the linear model.
- Unknown bias structure or revenue earned during learning changes the design problem.

Theorem 1 concerns worst-case coefficient MSE under the stated linear Gaussian model, with known response and bias dictionaries and constant source costs. It does not rule out lower-order finite-accuracy differences. Nonlinear response models can make information depend on unknown coefficients. The paper separately treats pilot estimation of noise variances while preserving known feature dictionaries. Compare this target with adaptive campaign profit and causal effects on purchases; M6 Section 6.28 supplies the interpretation.

Source: (Jasin et al., 2026). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7734298

## Slide 23: Implementation Checks

- Reconcile assigned counts and intended allocation.
- Check missing outcomes and tracking by assignment.
- Preserve the planned outcome horizon.
- Investigate exclusions that depend on treatment response.

A randomization protocol does not prevent differential tracking failures. Sample-ratio discrepancies can reveal implementation problems. Chance covariate imbalance alone does not invalidate a correctly implemented randomization.

Source: M6, Section 6.6, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 24: Prior Outcomes and Precision

Adjust the outcome using a pre-treatment measure $X$.

$$
Y_i^{\mathrm{adj}}=Y_i-\theta(X_i-\bar X)
$$

A predictive baseline can reduce residual variation while preserving the assignment comparison.

CUPED uses a pre-treatment covariate and an appropriately specified adjustment. The variance reduction does not create treatment variation or repair selection into treatment.

Source: M6, Section 6.15, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 25: mHealth Baseline Activity Improves Precision

Planning calculation uses historical user-level variance and a five-point target.

**Figure description:** The detectable-change curves compare unadjusted and prior-period-adjusted logging outcomes. The indicated sample sizes are 788 and 397 independent users per arm under the stated approximation.

[Editable TikZ](../06_Lecture_Notes/figures/M06_cuped_precision.tex)

These are power-planning implications of observed historical variances, not a realized intervention effect. The future population, outcome process, and assignment need to match the planning conditions.

Source: M6, Section 6.15, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 26: Model and Library Contributions

Synthetic counts: 100 assigned tasks per condition; common rubric and resource limits.

**Figure description:** Without the library, passing tasks rise from 60% with the earlier model to 65% with the newer model. With the library, they rise from 70% to 85%. The library gain increases from 10 to 20 percentage points.

[Editable TikZ](../06_Lecture_Notes/figures/M06_ai_factorial.tex)

The interaction is ten percentage points. Moving from the initial condition to the newer model with the library improves the imposed rate by twenty-five points. Independent assignments, valid reference outcomes, and fresh tasks would be required for an empirical causal comparison. These counts are constructed, with unfinished tasks counted as failures.

Source: Marketing Analytics Lecture Notes, M6 §6.19.

## Slide 27: An Interaction Calculation

The four rates are imposed teaching inputs.

```python
q00, q01, q10, q11 = 0.60, 0.70, 0.65, 0.85
model_alone = q10 - q00
library_after_model = q11 - q10
interaction = (q11-q10) - (q01-q00)
assert round(interaction, 2) == 0.10
assert round(model_alone + library_after_model, 2) == 0.25
```

A joint gain does not uniquely allocate the interaction to either component.

Run factorial.py to reproduce both paths to the joint change using exact rational arithmetic. Randomize at the team or project level when outputs share personnel, prompts, or helper code. Record actual cost alongside pass rates and resource ceilings.

Source: M6 §6.19. ../03_Data_and_Code/AI_Workflows/factorial.py

## Slide 28: A Fixed Model and Four Workflows

- Cross explicit information with independent development feedback.
- Reset each run and randomize cell order within repetitions.
- Freeze the program before evaluating August.
- Count failed and missing outputs among assigned attempts.

M6 §6.29 defines q_cf as the probability of a valid output for a fixed task and model configuration. The interaction is (q11-q01)-(q10-q00). Its sign describes complementarity for that outcome. Repeated runs on one task measure conditional variation; generalization requires additional task families. A trace suggests a diagnosis, while a controlled intervention identifies the effect of a component.

Source: (Li et al., 2026, §§8–9). Original course applications: ../01_Resources/35_Agent_Workflow_Evaluation/README.md ../03_Data_and_Code/Agent_Workflows/README.md

## Slide 29: Prompt Gains Depend on the Outcome Scale

| Workflow | Gain (pp) | Baseline Failures Removed |
| --- | --- | --- |
| Chatbot | 4.42 | 23.86% |
| Self-Repair | 1.78 | 23.40% |
| Agent | 0.79 | 26.15% |

One example versus none; 7,200 runs per prompt-by-workflow cell.

The no-example success rates are 81.49%, 92.40%, and 96.97%, leaving different amounts of failure available to reduce. Dividing the success gain by one minus the no-example success rate measures the fraction of remaining failures removed. On the additive scale, the agent-minus-chatbot interaction is -3.625 percentage points, yet a smaller gain near perfect success can remove the same fraction of failures. The scale therefore belongs in the estimand, and shared tasks and datasets determine the uncertainty unit. M1 §1.19 reconstructs the aggregates; M6 §6.31 develops the comparison.

Source: (Galiani et al., 2026). ../01_Resources/40_Econometric_Coding_Workflows/README.md

## Slide 30: Coding Exercise: An Experiment Plan

- Compute the factorial contrasts alongside the email effect.
- Change contribution, delivery cost, and the target effect.
- Specify an mHealth recommendation assignment with a fixed user denominator.

Run session_examples.py in the Lecture Examples folder S09. The mHealth experiment-planning scripts use historical variation and an explicitly simulated zero-effect assignment. Their output must remain labeled as planning and simulation. The AI_Workflows folder supplies complete standard-library calculations with synthetic inputs.

Source: M6, Section 6.13, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 31: Interference and Assignment Units

- Customers can share offers or affect one another.
- Stores can divert purchases from nearby locations.
- The assignment unit should reflect the likely spillovers.

If one treated store gains by taking business from a comparison store, the store-level difference can exceed the chain-wide gain. Cluster assignment changes both interpretation and precision.

Source: M6, Section 6.10, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 32: Assign Stores, Observe Customers

Synthetic promotion: balanced store assignment and equal store sizes.

**Figure description:** Twenty stores receive a promotion and twenty receive control. Each store has twenty customer outcomes with a shared store shock. Comparing store means preserves the equal-weight customer contrast.

[Editable TikZ](../06_Lecture_Notes/figures/M06_store_assignment.tex)

The effect is zero for every customer. Store shocks are independent across stores, and individual shocks are independent within and across stores conditional on the store shock. Mean net contribution is 100 dollars and marginal variance is 800 dollars squared. Equal customer counts make store and customer point estimates identical. The number of independent stores determines the contribution of shared shocks to uncertainty.

Source: M6 §6.30. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 33: A Zero-Effect Promotion

| Calculation | Estimate (Dollars) | p-Value |
| --- | --- | --- |
| Customer Rows | 4.334 | 0.0287 |
| Store Means | 4.334 | 0.3446 |

First simulated experiment; within-store correlation 0.3; true effect zero.

This is repetition zero from seed 20261125, retained without selecting a favorable result. Both are two-sided Welch calculations, with observation units differing. Customer-row inference permits unequal arm variances but omits within-store covariance. The store-mean standard error is 4.524 dollars, compared with 1.977 dollars for customer rows. A single experiment motivates evaluating the full procedure under repeated known-null experiments.

Source: M6 §6.30. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 34: Dependence Changes False Discoveries

Store means retain rejection rates near the nominal 5% level in this simulation.

**Figure description:** Across four correlations, customer-row rejection rates rise from 5.2% to 55.0%. Store-mean rates remain between 4.7% and 4.975%. Bars show Monte Carlo Wilson intervals.

[Editable TikZ](../06_Lecture_Notes/figures/M06_null_calibration.tex)

Each correlation uses 4,000 newly generated experiments, 40 stores, 20 customers per store, balanced assignment, and one prespecified test. The true effect is zero. At correlation 0.3, 1,796 customer-row tests reject compared with 188 store-mean tests. The theoretical variance ratio to independent customer sampling is 1+(m-1)rho, equal to 6.7 here. Gaussian shocks, equal sizes, complete outcomes, and independent stores define the simulation. The Wilson bars measure Monte Carlo uncertainty, not effect uncertainty or customer spread.

Source: M6 §6.30. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 35: A Treatment Arm Needs a Defensible Design

- Random assignment identifies a comparison.
- The content of each treatment still affects the customers who receive it.
- Include customer outcomes, refusal, and stopping conditions.

Randomization does not establish that a deceptive or harmful interface is acceptable. Separate analytical identification from the substantive and regulatory evaluation of each proposed treatment.

Source: ETHICS_AND_REGULATION.md, M6.

## Slide 36: Follow Purchases Through Returns

- Pressure and self-assurance can produce different purchase and return patterns.
- Prespecify the eligible population and both outcome horizons.
- For cancellation, measure intent, completion, and subsequent charges.

The verified abstract of the randomized online-retailing study reports stronger purchase responses alongside more returns under pressure nudges. Its full text remains unavailable in the collection. The directional result motivates balanced outcomes; exact effects and implementation details require the complete paper. A cancellation study should define eligibility at the initial request and compare lawful designs. See M6 Section 6.20.

Source: https://doi.org/10.1177/00222437231180494

## Slide 37: From Experiments to Generative Decisions

- Within-campaign comparisons can supervise a model that proposes new messages.
- The learned ranking inherits the outcome used to define success.
- Evaluate new proposals in their deployment setting.

Historical experimental comparisons train a language-model improver (Angelopoulos et al., 2026). The causal interpretation is tied to the randomized comparison and measured outcome. Transfer to new content requires new evidence.

Source: https://leekevin.io/caLM.pdf

## Slide 38: Human Review and Customer Evidence

- Check factual claims and consequential terms before deployment.
- Record customer understanding and the ability to refuse.
- A robust commercial payoff still requires a justified objective.

The Causal Alignment approach (Angelopoulos et al., 2026) includes human selection and acceptability checks. Their existence is material to a fair critique; their coverage remains a substantive question. Robust decision rules address a changed deployment distribution for a selected payoff (Farrell et al., 2026).

Source: https://leekevin.io/caLM.pdf https://arxiv.org/abs/2609.07633

## Slide 39: Correct Estimation and Unequal Exposure

| Synthetic Allocation | Revenue Effect | H Expected Loss |
| --- | --- | --- |
| L: 1/4; H: 3/4 | USD 2.0833 | USD 6.0313 |
| L: 1/2; H: 1/2 | USD 2.0833 | USD 4.0208 |

Dollars per eligible person for the effect; per H member for loss. One purchase opportunity.

M6 §6.37 uses the synthetic uniform-valuation population from M9 §9.17. Randomization is within group. The unequal allocation produces a naive pooled effect of USD 3.5985; stratification or inverse-probability weighting recovers USD 2.0833. H loss is relative to always receiving control. Expected population lost purchase shares are 7.5% and 5%. These assignment probabilities are invented and do not describe the published field validation (Dubé and Misra, 2021).

Source: ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 40: Who Ought to Bear Experimental Risk?

- Unbiased estimation supplies part of the justification for a decision.
- Exposure, severity, and feasible alternatives shape each person’s objection.
- Compare a price ceiling, compensation, and less burdensome offers.

Expected loss helps describe exposure. Scanlonian justification requires a principle and reasons, including the purpose and value of learning and the interests of those who bear costs. Ex ante and ex post contractualism differ; a small probability alone does not establish acceptability. Suikkanen (2019) proposes one synthesis. Even exact measurement of the revenue contrast leaves reasons concerning the objective and exposure unresolved. M9 §§9.34.3–9.34.5 compares instrumentally rational conduct with reasonable principles across pricing and public reassurance.

Source: https://doi.org/10.1007/s10892-019-09282-6 ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 41: Equal Historical Fit, Different Price Effects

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

## Slide 43: A Criticism Also Needs Evidence

- Nonrejection leaves a meaningful effect possible.
- It does not identify the realized effect.
- A possible contaminated control needs a documented exposure history.
- State what would strengthen or reverse the criticism.

Apply the same reasoning to the electricity case. Low sensitivity does not prove harm or uniquely explain a nonsignificant estimate. A cancelled-project construction motivates checking actual donor exposure; it does not establish that exposure. Preserve the source outcome, positive findings, and qualifications. The claim should be narrowed to what the evidence supports, and material uncertainty should remain visible.

Source: M6 §6.38. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md M9 §9.40.4. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 44: Identify the Effects of Each Learning Feature

Original synthetic population means; equal allocation and a common assessment.

**Figure description:** Four cells cross questions with alternative formats. Baseline is 60%, questions only 66%, formats only 68%, and both 77%. Formats add 8 points without questions and 11 with questions; the interaction is 3 points.

[Editable TikZ](../06_Lecture_Notes/figures/M06_learning_factorial.tex)

The package changes two features simultaneously and gains 17 points. Alternative off-diagonal means of 77 for questions only and 60 for formats only preserve the same package gain while assigning it entirely to questions. The four-cell design distinguishes these accounts. None of these means is a measured course outcome.

Source: M6 §6.39. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 45: Define Learning Before Evaluating the Tool

- Separate immediate comprehension, delayed retention, and transfer.
- Treat study time and selected formats as possible responses to assignment.
- Specify a common assessment, meaningful improvement, and uncertainty.

The published trial randomizes a learning package. A total-effect comparison allows the package to change how students use the permitted study time. Conditioning afterward on time or selected formats can change the estimand and create selection. A fixed-duration effect needs a design or identifying assumptions for that question. A pleasant experience and a supported objection remain distinct outcomes.

Source: M6, Section 6.39, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 46: Which Null Supports Reassurance?

- A zero-effect test asks whether the estimate distinguishes an effect from zero.
- A harm-margin test asks whether the data exclude a specified increase.
- Choose the outcome, population, horizon, and meaningful margin before interpreting the result.

A household assurance concerns a burden that matters to the affected person. Under the fixed-SE Gaussian approximation, the one-sided test has null theta at least delta and alternative theta below delta. Nonrejection of theta equal to zero supplies no rejection of this different null. The margin is a substantive premise, with its units and justification stated explicitly. The preferred residential coefficient is positive and meets the paper's 10% convention; the criticism concerns the unsupported move from nonrejection at 5% to harmlessness. M6 §6.47.

Source: ../01_Resources/51_Modern_Power_and_Harm_Bounds/README.md

## Slide 47: Different Questions Have Different Rejection Regions

Fixed Gaussian SE: USD 1.059/MWh; 5% tests; illustrative margin USD 2/MWh.

**Figure description:** The horizontal axis is a possible residential reference estimate in USD/MWh. The two-sided zero-null test rejects outside plus or minus 2.075. The positive-margin test rejects when the estimate is below 0.258. The observed 1.749 estimate falls outside both rejection regions.

[Editable TikZ](../06_Lecture_Notes/figures/M06_null_and_harm_regions.tex)

Both regions use the same fixed reported uncertainty. The zero-null test detects values far enough from zero. Evidence excluding an increase of two dollars per MWh instead requires a sufficiently low estimate. The point estimate of 1.749 satisfies neither rejection condition. This distinguishes tests of different hypotheses without changing the data. The reference exposure is 100 times 456/6804, a ratio of reported means. M6 §§6.47–6.49.

Source: ../01_Resources/51_Modern_Power_and_Harm_Bounds/README.md

## Slide 48: The Displayed Residential Increases Remain Unexcluded

| Margin | Power vs. Zero | Margin p | Folded p |
| --- | --- | --- | --- |
| USD 1/MWh | 15.7% | 0.760 | 0.756 |
| USD 2/MWh | 47.2% | 0.406 | 0.406 |
| USD 3/MWh | 80.9% | 0.119 | 0.119 |

Estimate USD 1.749/MWh; one-sided 95% upper bound USD 3.491/MWh.

The 41-treated-utility, 627-observation residential specification reports 0.261 with clustered SE 0.158 per exposure percentage point (Rana et al., 2026, Table 2, column 4, p. 23). Scale both by the 6.702-point reference exposure. Power is evaluated at each specified alternative; it is not observed power at the fitted effect. The positive-margin test, TOST, and scalar folded-normal equivalence test all fail at these illustrative margins. TOST p-values equal the displayed margin p-values. The last row shows why more than 80% power does not turn a realized nonrejection into evidence excluding the alternative. Fixed-Gaussian approximations and selected margins constrain the conclusion. M6 §6.49.

Source: ../01_Resources/51_Modern_Power_and_Harm_Bounds/README.md

## Slide 49: Newer Methods Require the Actual Design

- Panel power needs timing, covariance, assignment, and a specified effect.
- Pre-trend equivalence needs joint estimates and their covariance.
- Synthetic-control uncertainty needs the donor panel and prediction target.

Serial-correlation power (Burlig et al., 2020), staggered timing (Schochet, 2022), pre-trend testing and sensitivity (Roth, 2022; Rambachan and Roth, 2023; Dette and Schumann, 2024), and synthetic-control uncertainty (Cattaneo et al., 2021, 2025a, 2025b) require different inputs. These full-design procedures have not been run on the source study. The scalar folded-normal calculation adapts an established test discussed in the modern equivalence framework. An imposed bias bound of zero, 0.5, or one USD/MWh raises the residential upper limit to 3.491, 3.991, or 4.491; it does not estimate actual bias. Canceled-project exposure motivates institutional evidence about donors rather than a chosen standard-error multiplier. M6 §§6.48–6.50.

Source: ../01_Resources/51_Modern_Power_and_Harm_Bounds/README.md

## Slide 50: Experiment Discussion

- Would a conversion gain cover the campaign cost?
- What changes if only email openers enter the analysis?
- Which customer outcome could reverse the rollout decision?

Contribution uncertainty remains consequential even with a positive purchase effect. Returns, satisfaction, and service burden can alter the decision. The outcome set should reflect the intervention.

Source: M6, Section 6.11, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md
