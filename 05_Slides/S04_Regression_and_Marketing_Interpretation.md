# Regression and Marketing Interpretation

By Nathan Yang

Session 04. M3. 170 minutes.

[PDF](S04_Regression_and_Marketing_Interpretation.pdf) | [LaTeX](S04_Regression_and_Marketing_Interpretation.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Interpret regression coefficients with units, conditioning, and uncertainty.
- Assess omitted variables, interactions, dependence, and source bias.
- Justify controls and sample restrictions through the causal comparison.
- Distinguish estimator properties from the consequences of acting on estimates.

## Related Materials

- [M3. Regression, Interpretation, and Marketing Decisions](../06_Lecture_Notes/modules/M03_Regression.md)
- [Bad Controls and Project Exposure](../03_Data_and_Code/Bad_Controls/README.md)
- [Digital Usage and Customer Access](../03_Data_and_Code/Digital_Usage/README.md)
- [Human and Synthetic Evidence for Product Design](../03_Data_and_Code/Auxiliary_Data/README.md)
- [Human Calibration and Bias Restrictions](../01_Resources/31_Auxiliary_Data_and_Bias_Geometry/CALIBRATION_AND_ASSUMPTIONS.md)
- [Metrics, Statistical Rigor, and Consumer Harm](../01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md)

[Midpoint activity: Which Variables Belong in the Comparison?](activities/S04.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Decision and conceptual comparison |
| 20–55 | 8–16 | Mechanism and evidence |
| 55–75 | 17–21 | Interpretation and competing explanations |
| 75–100 | 22–26 | Which Variables Belong in the Comparison? |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Application and substantive consequences |
| 140–170 | 37–45 | Justification, challenge, and decision |

## Slide 1: Regression and Marketing Interpretation

Marketing Analytics. By Nathan Yang.

## Slide 2: A Busy Market and a Marketing Decision

Managers often promote when they already expect demand to rise.

![A merchant hangs lanterns while a festival crowd approaches the market.](assets/crowded_market.png)

**Image description:** A merchant hangs lanterns while a festival crowd approaches the market.

Sales and promotion can increase together because managers anticipate demand. The association combines the response to promotion with the reason for choosing it.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: Competitors and Store Sales

- Stores in markets with more competitors can have higher sales.
- Demand attracts firms and also raises sales.
- The managerial question concerns the effect of an additional competitor.

A positive cross-market association can combine the negative competitive effect with the selection of firms into high-demand markets. The mechanism determines which comparison is informative.

Source: M3, Section 3.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 4: A Conditional Mean

Relate store sales to observed marketing conditions.

$$
Y_i=\beta_0+\beta_1 X_i+\beta_2 Z_i+u_i
$$

The coefficient on $X_i$ describes its linear association holding included $Z_i$ fixed.

The outcome and regressors require explicit units and timing. A conditional association becomes a causal parameter only under the assumptions supplied by the design and model.

Source: M3, Section 3.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 5: Ordinary Least Squares

- OLS chooses coefficients to minimize squared residuals.
- A residual is observed sales minus fitted sales.
- The model summarizes the comparison supplied by the data.

The fitted residuals sum to zero when an intercept is included and the usual OLS solution exists. This algebraic property does not establish independence between treatment and unobserved demand.

Source: M3, Section 3.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 6: A Price is Chosen with Information

The observed price–sales slope combines response and price-setting information.

**Figure description:** A demand signal affects both price and sales. Price also affects sales, while customer needs and alternatives affect the outcome.

[Editable TikZ](figures/S04_timing.tex)

When managers raise prices in high-demand periods, a positive price–sales association can coexist with a negative customer response to price. The identifying comparison must address the information used to choose prices. A more flexible fit alone leaves that problem unresolved.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 7: Omitted Demand Reverses the Sign

Synthetic markets hold the underlying competitive mechanism fixed.

**Figure description:** Within-demand comparisons show a different relationship from the pooled trend because high-demand markets attract more competitors.

[Editable TikZ](../06_Lecture_Notes/figures/M03_omitted_demand.tex)

Market demand affects both entry and sales. Controlling for a valid measure of demand can change the regression coefficient by changing which observations are compared.

Source: M3, Section 3.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 8: Omitted-Variable Bias

Suppose demand $Z$ affects sales and is omitted from a regression on $X$.

$$
\widetilde\beta_1=\beta_1+\beta_2\frac{\Cov(X,Z)}{\Var(X)}
$$

The omitted association can offset or reverse the coefficient of interest.

This expression is the population linear-projection result under the stated model and orthogonality conditions. Its sign depends on both the effect of Z and its association with X.

Source: M3, Section 3.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 9: Price and Sales Units

- A level coefficient is sales units per dollar.
- A log-log price coefficient is an elasticity under the model.
- The exact change for a log outcome uses an exponential transformation.

A coefficient on a binary regressor in a log-outcome model implies a multiplicative change of exp(beta)-1 under the relevant conditional interpretation. A percentage-point change in a probability is a different unit.

Source: M3, Section 3.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 10: Interactions

Allow a message association to vary with account tenure $T$.

$$
Y=\beta_0+\beta_1 M+\beta_2 T+\beta_3 MT+u
$$

The message comparison at tenure $T$ is $\beta_1+\beta_3T$.

The main message coefficient applies at tenure zero under this parameterization. Centering tenure changes that reference point while leaving fitted values unchanged.

Source: M3, Section 3.5, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 11: A Comparison Changes with Tenure

Synthetic message-response model. Tenure determines the conditional comparison.

**Figure description:** The interaction changes the slope of the message comparison across customer tenure. A single main coefficient describes only the chosen reference tenure.

[Editable TikZ](../06_Lecture_Notes/figures/M03_interaction.tex)

The marginal comparison should be reported at meaningful tenures within the observed support. A crossing outside the sample range is an extrapolation.

Source: M3, Section 3.5, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 12: Uncertainty and Practical Importance

- Report effect size in managerial units.
- Cluster at the unit that shares outcome disturbances or assignment.
- Compare the interval with a decision-relevant magnitude.

A small p-value does not measure the size of an effect. A wide interval containing zero can also contain large economically consequential effects. The appropriate sampling unit depends on the design.

Source: M3, Section 3.6, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 13: P-Values Vary Across Experiments

Fixed true effects; independent synthetic store experiments.

**Figure description:** The zero-effect distribution is approximately uniform. An eight-dollar effect produces more small p-values with 160 stores than with 40 stores.

[Editable TikZ](../06_Lecture_Notes/figures/M03_pvalue_distributions.tex)

Twenty thousand experiments per scenario use independent Gaussian store means and balanced assignment. For an eight-dollar effect, rejection rates are 32.5% with 40 stores and 86.6% with 160. An independent repeat has the same fixed-effect power, including after a first rejection. One minus the observed p-value is not a replication probability. Discrete tests and approximate null distributions need their own calibration.

Source: M3 §3.19. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 14: A Price Average Leaves Household Burdens Unresolved

- The outcome is quarterly residential revenue divided by MWh sold.
- A USD 2/MWh average increase permits different allocations across households.
- Bill payments do not establish endorsement of the allocation rule.

The recurring electricity case concerns the October 2026 electricity paper (Rana et al., 2026). Its residential sample has 41 treated utilities and 627 utility-quarter observations. A synthetic example holds 1,000 households and one MWh each fixed: USD 2 more for everyone and USD 20 more for 100 households yield the same average. Fixed charges and riders can enter revenue. Distribution, comprehension, and authority need separate evidence. Complete calculations are in M6 §6.33.

Source: M2 §2.28 and M3 §3.19. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 15: mHealth: Same Change, Different Precision

| Uncertainty Unit | SE (pp) | Two-Sided p |
| --- | --- | --- |
| Paired Users | 1.379 | 0.000237 |
| Independent Days | 0.663 | 1.13e-14 |

340 users; June minus May 2016 logging: −5.123 pp.

Membership requires a recorded day before May within the established pseudonym-based cohort, with all zero-log users retained. May and June contribute 31 and 30 calendar days respectively. Accounting for the pairing produces a Student interval with 339 degrees of freedom of [-7.835, -2.411] percentage points, while deliberately treating the days as independent gives [-6.423, -3.823]. Both reject zero, illustrating why agreement on a decision can conceal an error in precision. The comparison describes a temporal change because no intervention assignment is observed.

Source: M3 §3.18. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 16: What the Logging Test Establishes

- Preserve the roster and distinct user-day counts.
- Carry both months together for each user.
- Justify the independence and reference distribution.
- Connect the result to observed logging and its units.

An absent entry is zero recorded logging, with food consumption unobserved. The paired test treats users as independent draws from a common paired-outcome distribution and does not incorporate platform-wide shocks. Inspect the code that constructs the standard error; a customer-level label is insufficient. The previously shown paired bootstrap uses a different interval construction from the Student interval here. Full reconstruction code appears in M3 §3.18.

Source: M3 §3.18. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 17: A Matching Coefficient Leaves the Variance Unchecked

- Preserve each user's two months together.
- Verify the uncertainty calculation separately from the estimated change.
- Compare with an intentionally independent-day calculation.
- State what the descriptive change supports.

M3 §3.18 reports the same June-minus-May estimate under both calculations. A coefficient-only checker accepts both, while the standard errors, intervals, and p-values differ. The coding benchmark motivates explicit assessment of each requested quantity. The required paired calculation follows the fixed measurement question and its user-level dependence. Statistical agreement does not establish an intervention effect.

Source: Original course example. Workflow motivation: (Galiani et al., 2026). ../01_Resources/40_Econometric_Coding_Workflows/README.md

## Slide 18: Panel Comparisons

- Customer effects absorb stable customer characteristics.
- Time effects absorb shocks shared within a period.
- Time-varying confounding can remain.

Fixed effects change the variation used for estimation. Stable preferences can be absorbed, while unobserved events that change both behavior and outcomes can still confound the within-customer association.

Source: M3, Section 3.7, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 19: mHealth: The Next Calendar Day

- Relate recorded category breadth to next-day recorded calories.
- Match exact adjacent calendar dates.
- State the included users, days, and calorie restrictions.

The next observed row can be several days later. Calling it next-day intake would change the time horizon. The food logs identify recorded quantities, and the regression remains an association.

Source: M3, Section 3.10, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 20: Screening and the Estimated Association

mHealth estimates retain the stated outcome timing and sample restrictions.

**Figure description:** The figure compares the association under the base sample and an imposed calorie-range restriction. The sample rule changes the observed support.

[Editable TikZ](../06_Lecture_Notes/figures/M03_mhealth_association.tex)

A robustness comparison should report which rows change and whether the estimand remains comparable. The range restriction is an imposed screen, not proof that excluded records are incorrect.

Source: M3, Section 3.10, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 21: The Coefficient Has Units

- Identify the units of both outcome and regressor.
- State the reference group for indicators.
- Interpret the change over an observed range.

A coefficient acquires economic meaning through its units and comparison. Extrapolation far beyond observed support can make a mathematically correct prediction irrelevant to the decision.

Source: Marketing Analytics Lecture Notes. [M3 lecture notes](../06_Lecture_Notes/modules/M03_Regression.md)

## Slide 22: Which Variables Belong in the Comparison?

- A retailer studies the effect of a promotion on purchases. Candidate controls include prior spending, exposure to the promotion, and a service contact that occurred afterward.
- Which controls would you retain for the stated effect, and which would change the question?
- Discuss in a small group and give one reason for your initial judgment.

A retailer studies the effect of a promotion on purchases. Candidate controls include prior spending, exposure to the promotion, and a service contact that occurred afterward.

Source: [Midpoint activity](activities/S04.md). [M3 lecture notes](../06_Lecture_Notes/modules/M03_Regression.md)

## Slide 23: Evidence for the Comparison

- Prior spending precedes assignment.
- Exposure can depend on assignment and customer behavior.
- A later service contact can be a consequence of treatment.

Identify what each statement supports before using it as a premise. Keep an observed fact, an illustrative condition, and a proposed interpretation distinct.

Source: [Midpoint activity](activities/S04.md). [M3 lecture notes](../06_Lecture_Notes/modules/M03_Regression.md)

## Slide 24: A Defensible Group Response

- Draw plausible causal paths for the candidate controls.
- Define whether the target is the total effect or a direct effect.
- Choose a specification and explain the role of each control.

Develop one connected response: the decision, its supporting comparison, and the consequence of the chosen assumption. A diagram can expose the link that needs evidence.

Source: [Midpoint activity](activities/S04.md). [M3 lecture notes](../06_Lecture_Notes/modules/M03_Regression.md)

## Slide 25: The Strongest Challenge

- What if the promotion itself causes the service contact?
- Would a smaller coefficient answer the same question?
- Did adding the control also change the sample?

Give the competing argument its strongest plausible form. Explain why it would change the recommendation, and identify the premise that must be examined.

Source: [Midpoint activity](activities/S04.md). [M3 lecture notes](../06_Lecture_Notes/modules/M03_Regression.md)

## Slide 26: Reasons for the Revised Decision

- A control needs a causal role and a temporal definition.
- Conditioning on a consequence can change the estimand.
- Compare the sample as well as the coefficient.

The appropriate adjustment follows the causal question. A useful pre-treatment predictor can improve precision under a randomized design, while conditioning on a mediator can remove part of the total effect. Explain the mechanism rather than ranking specifications by their number of controls.

Source: [Midpoint activity](activities/S04.md). [M3 lecture notes](../06_Lecture_Notes/modules/M03_Regression.md)

## Slide 27: Conditions Behind an Observed Response

Observed responses combine the intervention with surrounding conditions.

![Boats encounter different currents on the same river.](assets/hidden_currents.png)

**Image description:** Boats encounter different currents on the same river.

Observed movement combines the chosen action with surrounding conditions. Regression requires an account of those conditions before a causal interpretation.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 28: Prices Respond to Demand

- Managers can raise prices when demand is unusually strong.
- An observed price-sales regression can mix demand and pricing choices.
- An instrument needs relevance and a defensible exclusion restriction.

The course price simulation sets the true elasticity and the source of price endogeneity explicitly. A cost shifter is useful as an instrument only when its other paths to demand can be ruled out under the maintained setting.

Source: M3, Section 3.12, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 29: Evidence for an Advertised Claim

- A claim that a product cuts costs needs a suitable comparison.
- An association can reflect selection and omitted demand.
- The evidence should support the express and implied claim before publication.

The FTC advertising-substantiation policy requires a reasonable basis for objective claims before dissemination. The necessary support depends on the claim and consequences. This does not turn every regression into an advertising substantiation study.

Source: FTC Policy Statement Regarding Advertising Substantiation. https://www.ftc.gov/legal-library/browse/ftc-policy-statement-regarding-advertising-substantiation

## Slide 30: Bias Restrictions Supply Information

- A synthetic price contrast combines customer response with source bias.
- A feature contrast identifies preference when feature bias is excluded.
- An insignificant bias estimate does not establish that exclusion.

The four-profile model uses response features (1, feature, price) and auxiliary bias features (1, price). Unknown unrestricted price bias can offset a change in the primary price coefficient. Repetition reduces variance without resolving that confounding. M4 Section 4.24 supplies the full invented example and Python. This coefficient-identification result does not itself establish a causal purchasing effect. The empirical support for the exclusion is a separate claim from identification conditional on it. Hold the primary target fixed when enlarging the bias dictionary. M7 Section 7.37.2 gives the Table 1 sensitivity with the omitted Republican indicator.

Source: (Jasin et al., 2026). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7734298

## Slide 31: Controls Change the Income Comparison

Windows-use indices: media and information (MCI); content creation and computation (CCI).

The CCI income association changes sign after adjustment.

**Figure description:** MCI income coefficients decline from 0.05521 to 0.00209 and 0.00132; CCI changes from 0.04856 to -0.01821 and -0.01750 after controls and state effects.

[Editable TikZ](../06_Lecture_Notes/figures/M03_digital_controls.tex)

The slope measures index units per USD 10,000 of area median household income in 2021 dollars. Education is the college-degree share among adults 25 or older, and broadband is a household share. Keeping the records fixed while adding these controls changes the association represented by income. A causal interpretation would require a design that identifies an income intervention.

Source: (Pereira et al., 2026); original course calculations. ../01_Resources/38_Digital_Usage_and_Inclusion/README.md

## Slide 32: The Population Behind a Coefficient

- Equal ZIP weights describe the released geographic sample.
- Household weights change the geographic projection.
- An assistance effect needs an intervention and customer outcomes.

Household estimates do not supply Windows device counts. State intercepts allow different average levels but do not remove every unobserved source of variation. The calculation does not propagate ACS sampling error, differential-privacy noise, or spatial dependence. An improved residual fit supplies no causal identification.

Source: (Pereira et al., 2026); original course calculations. ../01_Resources/38_Digital_Usage_and_Inclusion/README.md

## Slide 33: Controls Need a Causal Role

Adjustment can remove confounding, remove a mechanism, or create selection.

**Figure description:** Four graphs compare a confounder, mediator, collider, and instrument-like predictor. Candidate controls are outlined in orange.

[Editable TikZ](figures/bad_control_paths.tex)

The role is defined relative to an intervention and outcome. Timing and predictive power alone do not justify adjustment. Competing graphs require institutional evidence. The pre-treatment collider and instrument-like examples show why simply retaining every early covariate is insufficient.

Source: ../01_Resources/44_Bad_Controls_and_Project_Exposure/README.md

## Slide 34: More Controls Can Change the Answer

| Synthetic Case | Unadjusted | Adjusted |
| --- | --- | --- |
| Mediator | 7 | 1 |
| Collider | 0 | −1 |
| Instrument-Like Control | 1.18 | 2 |
| Measured Confounder | 1.18 | 1 |

Exact finite populations; slopes in outcome units per treatment unit.

The mediator model has total effect 7 and direct effect 1. The collider model has true effect zero. The final two rows share a true effect of 1: conditioning on the instrument-like variable amplifies residual confounding; observing the confounder removes it. Full code and all observations are in Bad_Controls/control_paths.py.

Source: ../03_Data_and_Code/Bad_Controls/README.md

## Slide 35: Three Reasons a Coefficient Changes

A smaller coefficient needs a substantive explanation.

**Figure description:** Three parallel reasons for coefficient movement distinguish confounding adjustment, mediator adjustment, and sample change.

[Editable TikZ](figures/S04_coefficients.tex)

Compare the observation roster before attributing a coefficient change to adjustment. Then identify the variable’s causal role and the effect being estimated. Coefficient movement alone does not rank specifications by credibility or demonstrate that a suspected harm has disappeared.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 36: A Smaller Coefficient Needs an Explanation

- Define the total or direct effect before adjustment.
- Explain which paths the covariate closes or opens.
- Treat completion and response restrictions as conditioning.

A realized mediator coefficient need not be a controlled direct effect. A direct-effect interpretation requires additional identification and support conditions. Restricting to completed projects may select on viability and opposition; the graph and links to the outcome need evidence.

Source: ../01_Resources/44_Bad_Controls_and_Project_Exposure/README.md

## Slide 37: Unbiasedness Leaves the Decision Open

- Unbiasedness concerns the sampling expectation of an estimator.
- Type I and Type II errors concern a specified null and alternative.
- The action also requires consequences, affected people, and feasible alternatives.

Two unbiased estimators can have different variances; two rules using the same estimate can impose different losses. Fix the null as absence of the specified harm before naming false positives and missed harm. A lower significance level reduces false alarms while increasing missed harm at a fixed alternative. Whether that is preferable depends on the action and consequences. Decision-focused econometrics makes this comparison explicit (Manski, 2021).

Source: ../03_Data_and_Code/Evidence_Standards/README.md

## Slide 38: A Proportional Change and a Level Change

- A log outcome describes proportional differences.
- A level outcome preserves monetary units.
- Zero values require an explicit treatment.

The outcome transformation changes the estimand. A log specification can be useful for proportional responses, but dropping zero outcomes changes the sample. Report the relevant economic quantity and the population on which it is estimated.

Source: Marketing Analytics Lecture Notes. [M3 lecture notes](../06_Lecture_Notes/modules/M03_Regression.md)

## Slide 39: An Average Can Hide a Relevant Difference

- An interaction allows the comparison to vary.
- Define the groups before examining the result.
- Report uncertainty for the difference itself.

A significant coefficient in one group and an insignificant coefficient in another do not establish a difference between them. Estimate the contrast directly and keep its population and uncertainty visible.

Source: Marketing Analytics Lecture Notes. [M3 lecture notes](../06_Lecture_Notes/modules/M03_Regression.md)

## Slide 40: Fit Within the Sample and a New Policy

- A policy can move prices outside observed support.
- The fitted curve then relies more heavily on its form.
- State the changed incentives and available alternatives.

A model can interpolate observed behavior accurately while disagreeing with another model about an unobserved intervention. The decision needs evidence or explicit assumptions about that new comparison.

Source: Marketing Analytics Lecture Notes. [M3 lecture notes](../06_Lecture_Notes/modules/M03_Regression.md)

## Slide 41: A Narrower Interval for Which Quantity?

- Precision refers to a specified estimand.
- Additional controls can change that estimand.
- Compare the target as well as the interval width.

A narrow interval for a controlled direct effect cannot replace an uncertain estimate of total harm. Adjustment may improve precision or reduce it, depending on design and sample. The substantive question determines which gain matters.

Source: Marketing Analytics Lecture Notes. [M3 lecture notes](../06_Lecture_Notes/modules/M03_Regression.md)

## Slide 42: A Reasonable Challenge to the Claim

- Identify the proposed causal or welfare interpretation.
- Give a competing mechanism consistent with the evidence.
- Name an observation that could distinguish it.

A useful challenge explains how the alternative changes the recommendation. Repeating that correlation differs from causation leaves the institutional problem unspecified. Tie the objection to timing, information, or selection in this setting.

Source: Marketing Analytics Lecture Notes. [M3 lecture notes](../06_Lecture_Notes/modules/M03_Regression.md)

## Slide 43: The Same Average Can Conceal Unequal Burdens

Household electricity: a common average price increase can conceal different allocations across residents.

Synthetic monthly allocations. The same average leaves household burdens unresolved.

**Figure description:** Uniform and concentrated cost allocations yield the same aggregate price increase. Neither allocation reveals authority to assess or contest the rule.

[Editable TikZ](figures/S04_household_burdens.tex)

Both scenarios add USD 2,000 to bills for 1,000 households using one MWh each. Distributional evidence distinguishes the allocations. Agency evidence concerns access to reasons, review, correction, and remedy. The average price coefficient does not measure those relations. The complete calculation is in M6 §6.33.

Source: M9 §§9.25–9.26. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 44: Detection and Reassurance Across Two Cases

- Electricity: reported precision leaves positive price effects unresolved.
- Pricing: adjustment or pooling can weaken detection of a harmed group.
- Assess specified harms before using nonrejection to reassure consumers.

The common issue is whether the procedure could reliably detect a consequential burden. Inverse power expresses that question in economic units (Andrews, 1989). A pricing investigation must justify controls: redundant controls can reduce residual pricing variation, post-treatment controls can remove part of the total effect, and hierarchical pooling can shrink a subgroup signal. These are distinct mechanisms. The synthetic pooling example applies the conditional update documented in bayesm (Rossi, 2025) with a fixed posterior-credibility rule; actual false-flag rates differ. It is not a replication finding of consumer harm. Necessary confounders retain their role. If valid adjustment leaves the comparison weak, uncertainty remains a reason for proportionate inquiry, not a finding that consumers are unharmed. Residents and customers can reasonably challenge reassurance whose evidential premise fails (Scanlon, 1998, chapter 5). M6 §§6.34, 6.46.4 and M9 §9.83. Calling fewer flags evidence of less harm can give a seller an unsupported defense. The institutional analogy is juking the stats (Muller, 2018); intentional gaming requires additional evidence. In the synthetic pooling case, matching actual false flags restores equal detection. M6 §6.46.7.

Source: M6 §§6.34, 6.46.4; M9 §9.83. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md ; ../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/METHOD_CROSSWALK.md

## Slide 45: Regression Discussion

- Which comparison supports the coefficient?
- What variable could reverse its interpretation?
- Would the recommended action change across the reported interval?

A useful interpretation identifies the sample, units, conditioning, and causal scope before a recommendation. The source of variation matters as much as the regression command.

Source: M3, Section 3.8, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md
