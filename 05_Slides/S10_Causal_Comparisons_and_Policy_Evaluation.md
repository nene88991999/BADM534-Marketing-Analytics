# Causal Comparisons and Policy Evaluation

By Nathan Yang

Session 10. M6. 170 minutes.

[PDF](S10_Causal_Comparisons_and_Policy_Evaluation.pdf) | [LaTeX](S10_Causal_Comparisons_and_Policy_Evaluation.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Match a causal comparison to its target effect and exposure history.
- Explain the identifying conditions of DiD, regression discontinuity, and instrumental variables.
- Evaluate controls, support, staggered timing, and detection power.
- Distinguish grounds for investigation from a causal assertion or legal finding.

## Related Materials

- [M6. Causal Effects and Marketing Experiments](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)
- [Bad Controls and Project Exposure](../03_Data_and_Code/Bad_Controls/README.md)
- [Identification, Detection, and Consumer Protection](../03_Data_and_Code/Identification_and_Protection/README.md)
- [McDonald's Ice-Cream Availability](../03_Data_and_Code/McBroken/README.md)
- [Discount Response Curves and Marketing Decisions](../03_Data_and_Code/Dose_Response/README.md)
- [Causal Information and Individual Harm](../01_Resources/55_Identification_and_Consumer_Protection/CAUSAL_DESCRIPTION_GAP.md)
- [Optional Counterfactual Harm Exercise](../07_Labs/Evidence_Standards/COUNTERFACTUAL_HARM.md)

[Midpoint activity: A Control Group Exposed Before Opening](activities/S10.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Decision and conceptual comparison |
| 20–55 | 8–16 | Mechanism and evidence |
| 55–75 | 17–21 | Interpretation and competing explanations |
| 75–100 | 22–26 | A Control Group Exposed Before Opening |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Application and substantive consequences |
| 140–170 | 37–45 | Justification, challenge, and decision |

## Slide 1: Causal Comparisons and Policy Evaluation

Marketing Analytics. By Nathan Yang.

## Slide 2: Costs Before Completion

Costs can arise before a planned facility ever opens.

![A partly built bridge ends before reaching a village, while residents carry materials toward its foundations.](assets/unfinished_bridge.png)

**Image description:** A partly built bridge ends before reaching a village, while residents carry materials toward its foundations.

Investment can create obligations even when a planned facility never opens. Exposure needs an institutional definition.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: A Repair-Policy Question

- A policy may change the cost of restoring restaurant availability.
- A national before-after change also includes common shocks.
- The target is the change attributable to the policy over a defined horizon.

The McBroken setting motivates a causal question. The supplied panel does not by itself establish a valid untreated comparison for a policy affecting the same environment broadly.

Source: M6, Section 6.16, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 4: Difference-in-Differences

Subtract the comparison group's change from the treated group's change.

$$
\widehat\tau=(\bar Y_{T,post}-\bar Y_{T,pre})-(\bar Y_{C,post}-\bar Y_{C,pre})
$$

Parallel untreated trends connect the observed changes to a causal effect.

Different starting levels can be compatible with the design. The assumption concerns untreated changes, not identical outcome levels.

Source: M6, Section 6.8, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 5: The Counterfactual Trend

Synthetic outcomes. Treated sales rise 120 to 150 and comparison sales 100 to 110.

**Figure description:** The implied untreated treated-group outcome is 130. The observed treated outcome is 150, giving a 20-unit difference.

[Editable TikZ](../06_Lecture_Notes/figures/M06_did.tex)

The dashed path is an implied counterfactual. A treatment-specific demand shock at the same time would challenge the interpretation.

Source: M6, Section 6.8, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 6: Match the Check to the Causal Premise

- Examine assignment, pre-treatment outcomes, and institutional timing.
- Resampling assesses variation under its scheme; confounding needs its own evidence.
- Consider anticipation, spillovers, and changing composition.

A nonsignificant pre-trend test does not establish parallel trends. With staggered adoption and heterogeneous effects, the choice of comparison groups and aggregation becomes especially important. Stable estimates can preserve a common omitted cause. Require a stated premise for each check: recomputation, sampling variation, sensitivity to an observation, or a rival causal account. A passed diagnostic can constrain a concern without verifying every restriction. Domain knowledge and qualitative records can support a defended assignment argument. M6 §6.59.1; Hardt and Recht (2022), chapter 10, pp. 215–217 in the public version. An empirical challenge to a model retains its own identification conditions and scope. The minimum-wage study of 138 prominent US state increases during 1979–2016 reports approximately unchanged aggregate low-wage employment over five years, alongside imprecise evidence of reductions in tradable sectors (Cengiz et al., 2019, abstract and introduction). The historical argument already recognizes possible employment gains under employer wage-setting power (Stigler, 1946, pp. 360–361). Assess the subsequent policy inference and preserve qualifications on both sides. M6 §6.59.2.

Source: M6, Section 6.8, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md [Causal inference in practice](https://mlstory.org/causal-practice.html). ../01_Resources/48_Statistical_Virtues_and_Ontology/ECONOMICS_AND_SCIENTIFIC_RIGOR.md

## Slide 7: McBroken and the Comparison Group

A policy-analysis design requires a credible untreated comparison.

**Figure description:** The proposed policy timing, restaurant coverage, and observed availability represent separate objects. A national time comparison combines the policy with other contemporaneous changes.

[Editable TikZ](../06_Lecture_Notes/figures/M06_mcbroken_policy.tex)

The course case retains missing dates and unknown statuses. Those measurement issues should be addressed before interpreting an apparent policy break.

Source: M6, Section 6.16, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 8: Fewer Mentions Can Leave Incidence Unchanged

Wendy’s digital-menu clarification, February 2024: compare pricing-language mentions in earnings calls.

Observed calls around February 27, 2024; same comparison firms in both windows.

**Figure description:** In 90-day windows excluding the event day, the same 27 comparison firms have 27 calls each side. Occurrences fall from five to two, while two positive calls each side imply 7.41%.

[Editable TikZ](../06_Lecture_Notes/figures/M06_calls_windows.tex)

The event is Wendy's dated public clarification of digital-menu intentions. In all available comparison calls, incidence falls from 2/27 to 2/34 as coverage expands. The firm group name does not establish an untreated counterfactual.

Source: M6, Section 6.18, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 9: A Public Event Does Not Assign Treatment

- Define the window, event-day exclusion, and observed-call denominator.
- Compare common firms and alternative window lengths.
- A causal claim needs exposure, a counterfactual, and a specified outcome.

Run event_windows.py for 60-, 90-, and 120-day comparisons with call and firm weights. A change in communication is distinct from a change in pricing behavior or customer outcomes. Matching coverage removes one composition difference, not concurrent shocks.

Source: M6, Section 6.18, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 10: Regression Discontinuity

- Eligibility can change at a known score threshold.
- Nearby units require continuity of other outcome determinants.
- The resulting effect is local to the cutoff and compliance behavior.

Manipulation of the score and discontinuities in other policies threaten the comparison. Bandwidth and functional form should be assessed within the design.

Source: M6, Section 6.9, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 11: Instrumental Variables

- The instrument shifts treatment or price.
- Exclusion restricts its other paths to the outcome.
- Relevance alone does not establish exclusion.

Under the appropriate binary-treatment conditions, IV can identify a local effect for compliers. The interpretation depends on the assignment mechanism and monotonicity, as well as the first stage.

Source: M6, Section 6.9, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 12: Recommendation Logs Select Exposure

- Frequent buyers may usually see product A.
- Occasional buyers may usually see product B.
- Their raw click rates compare different customer populations.

A logged outcome is observed after a selected display. A policy comparison must account for the distribution of customers and actions that generated those observations.

Source: M6, Section 6.7.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 13: Exposure Adjustment Reverses the Ranking

Synthetic randomized logging within frequent and occasional buyer groups.

**Figure description:** Raw click rates favor A, 56% versus 41%. A common equally weighted population favors B, 45% versus 40%.

[Editable TikZ](../06_Lecture_Notes/figures/M06_exposure_reversal.tex)

The constructed logging design gives A probability 0.90 for frequent buyers and 0.10 for occasional buyers. B receives the complement. The common-population comparison holds customer mix fixed.

Source: M6, Section 6.7.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 14: Inverse-Propensity Policy Value

Weight each observed outcome by target-policy probability over logging probability.

$$
\widehat V(\pi)=\frac{1}{n}\sum_i\frac{\pi(A_i\mid X_i)}{p_0(A_i\mid X_i)}Y_i
$$

The denominator counts every eligible logged opportunity.

Identification requires the relevant exchangeability condition and positive logging support wherever the target policy acts. A randomized logging policy can supply known assignment probabilities.

Source: M6, Section 6.7.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 15: Support and Weight Concentration

- An action never shown to a group has no observed outcome there.
- Large weights amplify a small number of records.
- Clipping changes the estimator and its bias-variance tradeoff.

Zero support cannot be repaired by increasing a weight. Weight-concentration summaries are diagnostics and do not replace a variance calculation that respects dependence.

Source: M6, Section 6.7.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 16: A Zero Slope Can Conceal a Discount Response

Synthetic profit peaks at a 20% discount. Uniform randomization gives a zero linear projection slope.

**Figure description:** Discount varies from 0 to 40 percentage points. Known profit rises from USD 10 to USD 14 and returns to USD 10. A dashed horizontal line at USD 12.67 shows the population linear projection under uniform randomization.

[Editable TikZ](../06_Lecture_Notes/figures/M06_discount_response.tex)

Eligibility precedes the offer and profit is measured per customer over the promotion week. The projection is an exact uniform-randomization benchmark, separate from the observational sample. A constant slope does not characterize the decision-relevant shape.

Source: ../03_Data_and_Code/Dose_Response/README.md; ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 17: Adjustment for Selected Discount Intensity

Observed customer types affect both discount assignment and profit. The target gives each type equal weight.

$$
\xi_i=\widehat m(A_i)+\frac{\widehat f_A(A_i)}{\widehat\pi(A_i\mid X_i)}\{Y_i-\widehat\mu(X_i,A_i)\}
$$

Cross-fit the nuisance models, then smooth the adjusted outcomes over dose. Causal interpretation requires adequate support and measured confounders.

The outcome model predicts profit conditional on dose and observed type. The treatment model estimates a conditional density, measured per percentage point. m averages the outcome model over the target population; f_A averages the conditional density. The population identity is doubly robust when either nuisance model is correct under identification and regularity conditions. Correct nuisance models alone do not establish calibrated confidence intervals.

Source: (Kennedy et al., 2017), https://arxiv.org/abs/1507.00747v3; ../03_Data_and_Code/Dose_Response/README.md; ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 18: Conditional Support and Effective Sample Size

The weak-overlap sample has effective sample size near 2,400. Important dose-by-type comparisons remain nearly absent.

**Figure description:** Two panels share dose and density scales. Blue solid and orange dashed curves identify the two customer types. Lower assignment noise separates their concentrated dose distributions.

[Editable TikZ](../06_Lecture_Notes/figures/M06_dose_overlap.tex)

Both datasets have 2,400 customers and the same known causal response. Assignment noise SD changes from 0.9 to 0.22 on the logit scale. The reference weak-overlap sample has almost constant weights near one-half; rare observations with enormous weights are absent. Effective sample size measures concentration among observed weights and cannot establish conditional support. Weight clipping changes the residual correction and can remove double robustness when the outcome model is wrong.

Source: ../03_Data_and_Code/Dose_Response/README.md; ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 19: Pointwise Intervals and Curve-Wide Coverage

| Models Correct | Mean RMSE (USD) | Pointwise (%) | All 29 (%) |
| --- | --- | --- | --- |
| Both | 0.099 | 90.7 | 42.5 |
| Outcome | 0.058 | 85.7 | 23.5 |
| Density | 0.312 | 96.7 | 60.0 |
| Neither | 1.335 | 6.4 | 0.0 |

200 synthetic samples; conditional HC0 pointwise intervals. Whole-grid coverage has no nominal 95% guarantee.

Each sample has 2,400 customers. RMSE equally weights the 29 doses from 6 to 34, then averages across samples. Pointwise coverage first averages the indicators across samples at each dose and then averages doses. All 29 means that every pointwise interval contains its target in the same sample. The procedure holds fitted adjusted outcomes fixed and omits first-stage uncertainty and fixed-bandwidth smoothing bias. The fixed two-point bandwidth and 200 repetitions define a finite-design evaluation.

Source: ../03_Data_and_Code/Dose_Response/README.md; ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 20: Exposure Can Precede an Opening

Data-center projects: utilities may commit to infrastructure before a facility begins operating.

Opening status alone can misclassify exposure to infrastructure costs.

**Figure description:** Utility investment precedes either opening or cancellation. Both branches can reach a cost-allocation decision.

[Editable TikZ](figures/S10_timing.tex)

An opening-based design requires an account of earlier investment, anticipated demand, cancellation, and who bears sunk costs. This is a possible institutional pathway, not proof that every cancelled project raises residential bills. Contract, tariff, and billing evidence determine its relevance.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 21: A Comparison Group Must Match the Question

Each proposed control group needs an exposure argument.

**Figure description:** Three common comparison labels are paired with mechanisms that can invalidate an assumed lack of exposure.

[Editable TikZ](figures/S10_targets.tex)

A control label does not establish a clean counterfactual. Check economic exposure before choosing a convenient dataset and period. The effect of opening, the effect of project announcement, and the effect of utility investment are distinct estimands.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 22: A Control Group Exposed Before Opening

- A study dates treatment at a facility’s opening. Utilities can invest earlier, and some planned facilities never open. The proposed controls include places with cancelled projects.
- Would you retain this comparison group? Specify the project history you would investigate.
- Discuss in a small group and give one reason for your initial judgment.

A study dates treatment at a facility’s opening. Utilities can invest earlier, and some planned facilities never open. The proposed controls include places with cancelled projects.

Source: [Midpoint activity](activities/S10.md). [M6 lecture notes](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)

## Slide 23: Evidence for the Comparison

- Announcement, commitment, investment, and opening are different events.
- A cancelled project can leave sunk infrastructure costs.
- The party responsible for those costs depends on institutions.

Identify what each statement supports before using it as a premise. Keep an observed fact, an illustrative condition, and a proposed interpretation distinct.

Source: [Midpoint activity](activities/S10.md). [M6 lecture notes](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)

## Slide 24: A Defensible Group Response

- Define the economic exposure relevant to the household question.
- Draw the timeline for opened and cancelled projects.
- Specify which records are needed to evaluate the controls.

Develop one connected response: the decision, its supporting comparison, and the consequence of the chosen assumption. A diagram can expose the link that needs evidence.

Source: [Midpoint activity](activities/S10.md). [M6 lecture notes](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)

## Slide 25: The Strongest Challenge

- Could households in a control area share the utility’s costs?
- What if the investment was protected by a customer guarantee?
- How does the recent observation window affect the target?

Give the competing argument its strongest plausible form. Explain why it would change the recommendation, and identify the premise that must be examined.

Source: [Midpoint activity](activities/S10.md). [M6 lecture notes](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)

## Slide 26: Reasons for the Revised Decision

- Choose the estimand before the convenient time window.
- Evaluate exposure at the relevant utility and customer level.
- Keep announcement effects, opening effects, and cost allocation distinct.

A comparison is defensible through an institutional argument. The possibility of phantom projects motivates checking investment and allocation; it does not prove contamination in every area. Follow the pathway and retain evidence that rules it out.

Source: [Midpoint activity](activities/S10.md). [M6 lecture notes](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)

## Slide 27: Who Remains Comparable?

A narrower comparison can leave affected people outside the evidence.

![Two broad translucent ink washes share a narrow overlap; seed-like marks extend beyond it on both sides.](assets/common_support.png)

**Image description:** Two broad translucent ink washes share a narrow overlap; seed-like marks extend beyond it on both sides.

Restricting a comparison to common support changes the population addressed by the estimate. State whose outcomes remain represented and whether the policy decision concerns a broader population.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 28: Partial Pooling and Store-Level Bias

Randomized synthetic discounts. Pooling reduces aggregate error; Store 4 favors its separate estimate.

**Figure description:** Known, separate, and partially pooled curves for Store 0 with 12 customers and Store 4 with 300. Both panels share discount and profit scales. Shrinkage improves the small store and worsens the displayed large store.

[Editable TikZ](../06_Lecture_Notes/figures/M06_store_pooling.tex)

In one simulated dataset, twenty stores in four regions supply 2,188 observations, with discounts randomized independently within each store. Five-fold validation selects regional and store ridge penalties from observed outcomes. Partial pooling lowers equal-store RMSE to USD 0.512, compared with USD 0.936 for separate fits and USD 0.968 for complete pooling, yet Store 4’s RMSE rises from USD 0.249 under separate fitting to USD 0.550. The aggregate improvement therefore coexists with a worse result for one store. This single simulation establishes neither general dominance nor interval calibration.

Source: ../03_Data_and_Code/Dose_Response/README.md; ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 29: Spillovers Change the Outcome Comparison

Synthetic store network with effects beyond assigned units.

**Figure description:** A treated store can attract customers from a nearby comparison store. The difference between stores then mixes the direct effect with displacement.

[Editable TikZ](../06_Lecture_Notes/figures/M06_spillovers.tex)

The chain-wide outcome may change less than the treated-store outcome. Assignment and outcome aggregation should follow the managerial decision.

Source: M6, Section 6.10, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 30: Information and Exposure

- A recommendation can draw attention to an item.
- A personalized endorsement can also change beliefs.
- Separate interventions can identify these channels.

The MovieLens experiment discussed in the notes distinguishes recommendation and exposure-only conditions. The relevant outcome and information treatment should be stated before attributing a response to personalization.

Source: M6, Section 6.10.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 31: A Policy Value for Whom?

- Clicks and sales can rise while customer value falls.
- A causal estimate concerns the outcome that was actually measured.
- Record refusal, completion, and customer time when procedures change.

A valid causal effect on conversion does not identify the welfare effect without information about customer values and costs. The next measurement should address the missing part of the decision.

Source: ETHICS_AND_REGULATION.md, M6.

## Slide 32: Inclusion and Exclusion Can Both Fail

The treatment-affected covariate must be related to its untreated evolution.

**Figure description:** Synthetic treatment raises X by two. The true total effect is 4. Dropping information gives 5.5 and conditioning on the realized X gives minus 2. Baseline W supports reconstruction of the untreated trend.

[Editable TikZ](../06_Lecture_Notes/figures/M06_counterfactual_covariate.tex)

The example is a linear population calculation, not an implementation of the general Caetano et al. estimator. The imposed overlap and observed baseline information justify imputation. Flexible fitting would not replace those assumptions. See M6 §6.40 for the complete program.

Source: ../01_Resources/44_Bad_Controls_and_Project_Exposure/README.md

## Slide 33: Project Uncertainty Within 2020–2025

- 2023: an official cancellation follows inadequate community support.
- 2025: large-load risks and project disruptions receive explicit attention.
- Trace commitments and cost recovery before labeling donors unexposed.

The Cascade Locks announcement documents cancellation, not stranded utility costs. LBNL’s January 2025 brief and Ohio Power’s July 2025 tariff establish contemporary attention to financial exposure. Data Center Watch documents substantial disruption late in the period but lacks a consistent historical all-project denominator. The records do not establish contamination of actual donors.

Source: ../01_Resources/44_Bad_Controls_and_Project_Exposure/README.md

## Slide 34: Opening Can Follow Economic Exposure

Phantom data centers: a synthetic comparison includes completed, cancelled, and unexposed projects.

The baseline and donor population change the comparison.

**Figure description:** Four synthetic utility price histories yield comparisons of 10, 7, and 4 dollars per MWh under different baselines and donors.

[Editable TikZ](../06_Lecture_Notes/figures/M06_project_windows.tex)

Measuring from before commitments gives a completed-project increment of 10, from which equal canceled and unexposed donor weights subtract 3. Starting after commitments instead measures the additional operating increment of 4. The canceled-project costs are constant over this shorter interval and consequently contribute no change to that DiD. The effect of the window therefore depends on dated obligations and donor weights, which are needed for an assessment of the paper.

Source: ../03_Data_and_Code/Bad_Controls/README.md

## Slide 35: Design Opportunities Can Select the Question

- Defend the question’s importance alongside design feasibility.
- Ask how institutional access selects the available records.
- Retain canceled and pending projects when the question concerns the pipeline.

Recent operating records may omit the stages that generate the burden of interest. Selection can cause an internal-validity problem when the counterfactual is wrong and an external-validity problem when a valid selected-population effect is generalized. A stated reason for a time window does not establish either validity condition. New data and precise estimation can coexist with a fundamentally inadequate comparison. Original Mixtape §6.1.4 advises learning institutional assignment rules and building relationships to locate discontinuities. This can improve the chosen design. The further question concerns projects excluded by access and design availability. An access holder may expose billing records while withholding disputed obligations; this is a hypothetical selection mechanism, not a claim about a documented sponsor. A defensible baseline and donor group remain necessary for the proposed causal comparison. M9 §9.90.3; https://mixtape-1ed.netlify.app/06-regression_discontinuity.

Source: ../01_Resources/44_Bad_Controls_and_Project_Exposure/README.md

## Slide 36: Household Bills Exist; the Causal Link Requires Work

- EIA collects supplier billing data and publishes household expenditure microdata.
- Project histories, cost recovery, offsets, and household records require defensible linkage.
- Even complete realized bills reveal only one project history per household.

The claim that actual household costs will never be collected is contradicted by RECS. Access restrictions can still obstruct project-level research. Separate the absence of a linked file from the absence of a causal counterfactual. January 2026 company correspondence documents confidentiality for some bespoke contracts and recognizes regulatory exceptions; it does not establish exposure of the paper’s 2020–2025 donors.

Source: M6 §6.43. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md; https://www.eia.gov/consumption/residential/faqs.php

## Slide 37: Unresolved Causation and Proportionate Inquiry

- Project records can establish exposure before a precise bill effect is estimated.
- Compare the costs of seeking records, limiting exposure, and imposing a remedy.
- State authority, review, and evidence that would change the action.

Phantom projects could expose comparison utilities to infrastructure costs before opening or after cancellation. Determining actual contamination requires project and utility records. An imprecise realized-price estimate establishes neither harmlessness nor harm by itself. Credible mechanism evidence can support an investigation; a sanction requires separate factual and legal predicates. Current United States merger guidance considers documents, testimony, structure, and economic analysis, but is nonbinding agency guidance and concerns a distinct legal setting (DOJ and FTC, 2023). M6 §6.45.

Source: ../01_Resources/47_Evidence_Standards_and_Error_Costs/README.md

## Slide 38: Identification, Detection, and the Decision to Wait

- Identification concerns a causal target under assumptions.
- Power concerns detection under a specified effect and design.
- Waiting exposes people to consequences while the effect remains unresolved.

A consumer-protection office observes a staggered fee rollout. It must decide whether to obtain records, offer a way to dispute charges, or wait. A defensible causal assertion and a reasonable decision require separate arguments. Weak information can justify withholding an assertion while strengthening the case for inquiry. Correcting an invalid standard error can expose existing uncertainty; it does not create evidence of safety. The consequence of either error depends on the action and affected people.

Source: M6 §§6.52–6.55. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 39: Precision and the Effect Being Estimated

| Synthetic Effect Path | Target | TWFE Mean | Group-Time Mean |
| --- | --- | --- | --- |
| Constant USD 6 | 6 | 6 | 6 |
| Delayed USD 15 in Two Cells | 6 | 0 | 6 |

USD per customer per month. Constant-effect power: 78.2% for TWFE; 70.5% for the group-time average.

Three cohorts have 25 markets each and four periods. Early adopts in period 1, Late in period 2, and Never remains untreated. The target equally weights five treated cohort-period cells. Independent Gaussian market-period noise has known standard deviation USD 10; untreated means contain additive cohort and period effects. The two-sided zero-null test uses a five-percent threshold. With constant effects, pooling has a genuine precision advantage. With harm of USD 15 only in Early’s last two periods, TWFE gives those cells zero treatment-effect weight: its expected coefficient is zero and rejection is 5.0%. The group-time estimator still targets USD 6 with 70.5% power. Both cases are necessary to judge the restriction.

Source: M6 §§6.52–6.55. ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 40: Sparse Comparisons Leave More Harm Undetected

Synthetic staggered adoption: reduce the number of never-treated markets while holding the harmful effect fixed.

Synthetic USD 6 effect: power falls from 70.5% to 30.3% when credible comparison markets fall from 25 to 5.

**Figure description:** Two power curves hold the group-time estimator, five-cell target, treated-market counts, and noise distribution fixed. The curve with five Never markets lies below the curve with 25; a vertical reference marks a six-dollar fee increase.

[Editable TikZ](../06_Lecture_Notes/figures/M06_did_detection.tex)

Each treated cohort retains 25 markets. Only the number of Never markets changes. At USD 6, the chance of nonrejection rises from 29.5% to 69.7%. Removing an invalid comparison can reveal inadequate information for detection. Reintroducing it requires defending its comparability; a narrower interval alone supplies no defense. Compare obtaining more evidence, a reversible safeguard, and continued exposure. These are known-variance synthetic calculations, not estimates from the electricity paper. The available comparison population and covariance structure are needed for power in a real design.

Source: (Baker et al., 2026, pp. 538–539). https://psantanna.com/files/DiD_JEL.pdf ; complete Python: ../03_Data_and_Code/Identification_and_Protection/README.md

## Slide 41: A Noisy Diagnostic More Often Passes

| True Pre-Trend Difference | Standard Error | Probability of Passing |
| --- | --- | --- |
| USD 2 | USD 1 | 48.4% |
| USD 2 | USD 3 | 89.8% |

Synthetic scalar diagnostic. Passing means failing to reject zero at the two-sided five-percent level.

The true violation is held fixed. Increasing noise makes an insignificant diagnostic more likely. This calculation concerns a single pre-trend contrast, with a known Gaussian standard error. It is distinct from selecting final effect estimates after a joint pre-trend test. Such selection can distort estimates and coverage when pre- and post-period estimators are related (Roth, 2022). A passed test needs an assessment of which violations it could detect. The next decision is whether the design supports the relevant claim and what further evidence would resolve the uncertainty.

Source: (Roth, 2022), §§II–III. https://www.jonathandroth.com/assets/files/roth_pretrends_testing.pdf ; M6 §6.54.

## Slide 42: Causal Assertion and Protection Require Reasons

A credible concern can justify investigation before a precise causal estimate exists.

**Figure description:** Evidence about a burden leads to two connected judgments: causal assertion and a protective response. Unresolved causal uncertainty enters the comparison of severity, delay, alternatives, and rights. Waiting also allocates consequences.

[Editable TikZ](../06_Lecture_Notes/figures/M09_identification_and_protection.tex)

An institution can decline to assert a causal effect and still owe a reasonable inquiry. A household’s concern does not become morally relevant only when it fits an event-study design. Separate the threshold for requesting information, the threshold for asserting causation, and the grounds for a remedy. Each action has different burdens. A methodological convention cannot decide which person should bear uncertainty. Decision theory and inductive risk make the consequences of error relevant to the choice; reasonable rejection requires attention to affected persons.

Source: (Manski, 2021; Douglas, 2000; Scanlon, 1998, chapter 5). Reading links: ../01_Resources/55_Identification_and_Consumer_Protection/README.md

## Slide 43: Causal Findings Remain Revisable

- A causal label states the intended claim. Its warrant depends on evidence and assumptions.
- New evidence can change the measurement, comparison, or causal interpretation.
- Presenting a provisional estimate as settled truth can mislead before any later reversal.

The DiD checklist asks how the research question can be expressed as an average treatment effect and permits abandoning DiD (Cunningham, n.d., §10.14). Within a DiD project this is useful discipline. Generalizing it into a standard of empirical worth requires an argument. The textbook also emphasizes institutional knowledge and design failures, which constrains the criticism. A causal label supplies no additional entity or warrant that binds a local contrast into a general explanation. The unity argument concerns ontological grounds, which differ from empirical causes (Betti, 2015, chs. 2–3). The course application asks which relations among intervention, outcome, population, mechanism, and decision are actually supported. The review identifies curricular and institutional risks; it does not measure an effect on readers. Truth concerns whether a proposition holds; epistemic warrant concerns the reasons for accepting it. An identification theorem is conditional, and a confidence interval ordinarily addresses sampling variation under its maintained assumptions. A claim can be overstated even if later vindicated; a qualified judgment can later be revised. Different findings across populations or periods may concern different propositions. M9 §9.89.5 develops this ex ante criticism.

Source: [Chapter review](../01_Resources/55_Identification_and_Consumer_Protection/CHAPTER_REVIEW.md). M9 §9.89. [Remix §10.14](https://mixtape.scunning.com/10-complex_diff_in_diff).

## Slide 44: Evidence That Could Defeat the Claim

- Specify a rival account of the observed price pattern.
- Seek records that favor the rival as well as the preferred account.
- State what would require narrowing or withdrawing the claim.

An institutional inquiry can proceed while a causal magnitude remains uncertain. The records must distinguish anticipated recovery from approved and collected amounts, and account for arrangements that protect households. Trace investment, recovery requests, approval, billing, customer classes, guarantees, and offsets. Flat average prices could coexist with delayed recovery, offsetting demand changes, or burdens concentrated on a customer class. These are hypotheses requiring evidence. The Remix courtroom analogy assigns the researcher a prosecution role while also demanding falsification. A prosecutor’s directed brief creates a tension with inquiry that allows the question and preferred conclusion to change. Preserve the text’s actual safeguards and ask whether the researcher has sought the strongest rival account. M6 §6.59 and M9 §9.90.4; Cunningham, The Remix, §9.7, https://mixtape.scunning.com/09-difference_in_differences.

Source: Marketing Analytics Lecture Notes. [M6 lecture notes](../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md)

## Slide 45: Same Interventions, Different Individual Harm

| Exact Population Quantity | A | B |
| --- | --- | --- |
| Success: existing service | 50% | 50% |
| Success: new policy | 50% | 50% |
| Average effect | 0 | 0 |
| Share harmed | 0% | 50% |

Synthetic, equally weighted customers; success is resolution within 30 days.

Two independent fair binary latent variables determine assignment and response. A leaves every response unchanged; B reverses it. All nine hard-intervention settings on policy and outcome give identical full joint distributions. Each variable is natural or fixed to zero or one. Fixing the outcome is a formal operation, not necessarily an available service action. The models differ in joint potential outcomes, with zero sampling uncertainty. Additional independent customers under the same interventions cannot reveal the pairing. Monotonicity plus the exact zero average would exclude B, but randomization does not establish monotonicity. B is unfaithful despite full support; no independently known minimal graph or faithfulness is assumed. The models have no assigned prior probabilities. The earlier positive-average example remains in M6 §6.58. Adapted from Bareinboim et al. (2022, Example 27.6) and Emadi (2026, version 2).

Source: M6 §§6.58.2–6.58.3. [Sources and assumptions](../01_Resources/55_Identification_and_Consumer_Protection/CAUSAL_DESCRIPTION_GAP.md). [Exact Python and tables](../03_Data_and_Code/Causal_Evidence_and_Unity/README.md).
