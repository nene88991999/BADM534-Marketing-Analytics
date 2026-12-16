# Adaptive Recommendations and Marketing Budgets

By Nathan Yang

Session 13. M8. 170 minutes.

[PDF](S13_Adaptive_Recommendations_and_Marketing_Budgets.pdf) | [LaTeX](S13_Adaptive_Recommendations_and_Marketing_Budgets.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Trace recommendation feedback and evaluate list objectives against customer goals.
- Allocate budgets through marginal response and assess forecasts after demand changes.
- Distinguish response uncertainty from justification of the objective.
- Match evidence and safeguards to investigation, protection, or remedy.

## Related Materials

- [M8. Current Topics and Integrated Marketing Decisions](../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md)
- [Synthetic Lecture Examples](../03_Data_and_Code/Lecture_Examples/README.md)
- [Evidence Thresholds and the Costs of Error](../03_Data_and_Code/Evidence_Standards/README.md)
- [Recurring mHealth Examples](../03_Data_and_Code/mHealth/recurring_examples/README.md)
- [Regret and Collective Exit](../01_Resources/49_Online_Engagement_and_Agency/REGRET_AND_COLLECTIVE_EXIT.md)

[Midpoint activity: A Budget with Competing Claims](activities/S13.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Decision and conceptual comparison |
| 20–55 | 8–16 | Mechanism and evidence |
| 55–75 | 17–21 | Interpretation and competing explanations |
| 75–100 | 22–26 | A Budget with Competing Claims |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Application and substantive consequences |
| 140–170 | 37–45 | Justification, challenge, and decision |

## Slide 1: Adaptive Recommendations and Marketing Budgets

Marketing Analytics. By Nathan Yang.

## Slide 2: Exposure Shapes What is Learned

Repeated recommendations can reinforce the same observed choices.

![A deeply worn garden loop returns to one flower bed while leaf-covered branches lead toward other groves.](assets/exposure_feedback.png)

**Image description:** A deeply worn garden loop returns to one flower bed while leaf-covered branches lead toward other groves.

Repeated exposure generates more observations for the same options. Evaluate how the policy changes the evidence available for later rankings and whether exploration reaches useful alternatives.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: An Adaptive Policy

- A model selects exposure using existing interaction histories.
- Customers respond to the displayed options.
- Retraining incorporates those selected responses.

The policy changes the environment that supplies future training data. The update rule and retraining schedule belong in the definition of the intervention.

Source: M8, Section 8.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 4: Selected Exposure Creates a Feedback Loop

Recommendation choices change exposure and the observations available for subsequent model training.

**Figure description:** Recommendations affect exposure, exposure affects observed responses, and those responses inform subsequent training and recommendations.

[Editable TikZ](../06_Lecture_Notes/figures/M08_feedback.tex)

A popularity loop can concentrate observation among already visible items. Randomized exploration or additional evaluation data can change what the system learns.

Source: M8, Section 8.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 5: A Reward Selects What the Policy Pursues

A more effective optimizer increases the importance of the chosen objective.

**Figure description:** Three reward definitions point to different outcomes. The diagram leaves their moral ranking open to argument.

[Editable TikZ](figures/S13_objectives.tex)

Reward engineering is a substantive choice. A policy can learn accurately while pursuing continued use that a customer wants to stop. Evaluate who selected the reward and which feasible alternatives respect the customer’s purposes.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 6: The Evaluation Horizon Includes Learning

A temporary intervention can persist through subsequent model updates.

**Figure description:** The intervention changes responses during the campaign. A retrained model can preserve information from those responses after the campaign ends.

[Editable TikZ](../06_Lecture_Notes/figures/M08_policy_horizon.tex)

Freezing the model blocks the retraining channel but can leave direct changes in customer behavior. These policies require separate definitions and, where feasible, separate comparisons.

Source: M8, Section 8.1.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 7: Demand Changes Can Break Earlier Coverage

| Calibration | Reference | Demand +25 |
| --- | --- | --- |
| Pooled | 90/100 | 5/100 |
| Within Segment | 98/100 | 10/100 |

Same synthetic stores; forecasts and calibration remain fixed.

Demand rises by twenty-five units at every evaluation store. Pooled width remains twenty and average segment width remains 20.8. The calculations describe an imposed change in demand conditional on the same features. Chronological evaluation uses only outcomes observed by the forecast origin, including any label delay. A recent calibration window alone does not restore the ordinary exchangeability guarantee. Different horizons and dependent observations require methods and evaluation appropriate to those settings.

Source: M8 §8.21; complete Python in M7 §7.24.3. ../03_Data_and_Code/Conformal_Prediction/demand_intervals.py

## Slide 8: Customer Goals and Platform Objectives

- Clicks reveal a response within an offered environment.
- Considered preferences can differ from immediate engagement.
- Measure satisfaction, unwanted repetition, and customer-stated goals.

A higher click count can coexist with regret or frustration. A system can combine behavior with explicit goals while recognizing that each measure has its own errors.

Source: M8, Section 8.2.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 9: A List Objective

A list combines item relevance with category variety.

$$
J(L)=\sum_{j\in L}s_j+\lambda K(L)
$$

The variety weight $\lambda$ is expressed in the same units as the relevance score.

A weighted sum requires a substantive choice of scales and tradeoffs. A customer replenishing a familiar basket may prefer a different weight from a customer seeking variety.

Source: M8, Section 8.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 10: Two Three-Item Lists

| List | Relevance | Categories | Value at 0.30 |
| --- | --- | --- | --- |
| A, B, C | 2.50 | 2 | 3.10 |
| A, C, D | 2.30 | 3 | 3.20 |

Synthetic scores. The lists tie at a variety weight of 0.20.

Suppose A and B are coffee, C is tea, and D is fruit, with the relevance scores shown. Increasing category variety reduces total relevance by 0.20 under these scores.

Source: M8, Section 8.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 11: Model-Based and Experimental Evidence

- A fitted choice model can compare alternative recommenders.
- A randomized perturbation can test predicted response patterns.
- Engagement, retention, revenue, and welfare are distinct outcomes.

The Netflix study discussed in the notes uses a fitted choice model and an experimental check. Its replacement-recommender comparisons are model-based counterfactuals with specific exposure conditions.

Source: M8, Section 8.1.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 12: Marketing-Mix Modeling

- Weekly channel spending can have delayed effects.
- Response can saturate at high exposure.
- Spending decisions can respond to anticipated demand.

Trend, seasonality, promotions, and media can move together. A fitted media component requires an identification argument before it is interpreted as a causal contribution.

Source: M8, Section 8.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 13: Carryover

A geometric accumulated-exposure measure retains earlier spending.

$$
a_t=s_t+\rho a_{t-1},\qquad 0\leq\rho<1
$$

A 100-unit pulse with $\rho=0.5$ gives 100, 50, 25, and 12.5 in successive periods.

This definition is unnormalized. Under constant spending s, its long-run level is s divided by one minus rho. Coefficients must follow the implementation's normalization.

Source: M8, Section 8.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 14: Saturation and the Next Dollar

A concave response has declining marginal contribution.

$$
R(s)=A[1-\exp(-s/b)],\qquad R^{\prime}(s)=\frac{A}{b}\exp(-s/b)
$$

Budget transfers depend on marginal response at the current allocation.

Average response summarizes all earlier units of spending. The next small transfer depends on the local slope, with units of contribution per spending unit.

Source: M8, Section 8.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 15: The Next Dollar Faces an Opportunity Cost

Allocation compares marginal returns under the same budget constraint.

**Figure description:** A fixed budget can fund additional spending in either channel; each changes incremental contribution.

[Editable TikZ](figures/S13_budget.tex)

Average historical returns combine earlier spending levels and selection. A budget reallocation requires the response to the next dollar, including carryover and constraints. Uncertain response curves call for sensitivity and informative experimentation.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 16: Average and Marginal Returns Can Disagree

Synthetic known response curves. Total spending is fixed at 60 thousand dollars.

**Figure description:** At the starting allocation, A has higher average return while B has higher marginal return. A transfer from A to B increases total contribution.

[Editable TikZ](../06_Lecture_Notes/figures/M08_marginal_returns.tex)

The response curves are 100 times one minus exp(-sA/20) and 80 times one minus exp(-sB/40). The interior allocation equalizes marginal returns.

Source: M8, Section 8.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 17: The Objective Changes the Chosen Discount

| Objective | Discount (%) | Profit (USD) | Complaints (%) |
| --- | --- | --- | --- |
| Revenue | 23.2 | 13.898 | 6.38 |
| Profit | 20.0 | 14.000 | 5.00 |
| Profit With Cap | 14.1 | 13.652 | 2.99 |

Known synthetic functions; 0.1-point search grid. The 3% complaint cap is an imposed exercise condition.

For a hypothetical promotion week, set the list price to USD 20, unit cost to USD 4, and mean profit to 10+0.4a-0.01a squared per eligible customer. Expected quantity equals profit divided by the unit margin, so revenue follows by multiplying that quantity by price. With complaint probability set to 0.01+0.0001a squared, imposing the illustrative cap reduces profit by approximately USD 0.348 relative to the unconstrained maximum. This calculation identifies the tradeoff under the stated assumptions; the cap still needs an independently justified legal or ethical basis.

Source: ../03_Data_and_Code/Dose_Response/decision_objectives.py; ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 18: Estimated Responses and Customer Judgment

- A search over estimated curves also selects estimation noise.
- A proposed intensity needs support and independent policy evaluation.
- Complaint rates leave consent, truthful communication, and refusal to be assessed.

The preceding table optimizes known functions. Estimated curves introduce sampling and modeling uncertainty, especially near boundaries and in poorly represented groups. Customer agency requires reasons for the practice and safeguards that remain binding when profit falls. M9 Section 9.18.1 connects this distinction to Kantian respect and Confucian trustworthiness. The observational mHealth logs do not establish effects of assigned notification intensity.

Source: ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md; ../03_Data_and_Code/Dose_Response/README.md; ../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md

## Slide 19: Restoration Changes Who Can Reach Service

Synthetic inputs. Bounds describe the unknown store status; population denominator: 800.

**Figure description:** Restoring A raises the access bounds from 68.75–87.50 percent to 81.25–100 percent. Restoring D leaves both bounds unchanged. Known and possible access use distinct markers on a common scale.

[Editable TikZ](../06_Lecture_Notes/figures/M08_access_priorities.tex)

Both restorations lower the unavailable share among four known-status stores from one-half to one-quarter. A provides an option within five minutes to 100 people at W0. E2 already reaches C in two minutes, so D adds no people under the threshold. It still shortens travel for some origins. The bounds reflect unknown U, conditional on imposed graph times and population weights.

Source: Marketing Analytics Lecture Notes. M8 §8.23 and M9 §9.18.2. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 20: Profit and Access Can Rank Actions Differently

| Action | Profit Gain / Week | Newly Served |
| --- | --- | --- |
| Restore A | 20 dollars | 100 people |
| Restore D | 40 dollars | 0 people |

Equal restoration costs; imposed gains and five-minute access threshold.

Profit gains are hypothetical inputs, not estimated sales effects. Profit selects D; expansion of threshold-defined access selects A. A travel-time-savings objective can capture benefits of D that this threshold omits. Examine customer purposes, feasible alternatives, affordability, and the firm’s service commitments when justifying an objective. A Kantian assessment concerns the action’s maxim and respect for persons; a Confucian assessment can examine reliability and role obligations. Neither supplies a universal five-minute service standard.

Source: Marketing Analytics Lecture Notes. M8 §8.23 and M9 §9.18.2. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 21: A Past Campaign Can Affect the Present

- Carryover links earlier exposure to later response.
- A short window can miss delayed effects.
- Separate carryover assumptions from seasonal patterns.

The carryover parameter determines how an earlier campaign contributes to the current outcome. Simultaneous seasonal demand can create a similar pattern. The decision needs evidence or sensitivity for that distinction.

Source: Marketing Analytics Lecture Notes. [M8 lecture notes](../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md)

## Slide 22: A Budget with Competing Claims

- A firm can spend its next marketing budget on a high-return audience or improve access for an underserved group. Historical returns favor the first audience, but exposure and capacity differ.
- How would you allocate the next dollar under the shared budget?
- Discuss in a small group and give one reason for your initial judgment.

A firm can spend its next marketing budget on a high-return audience or improve access for an underserved group. Historical returns favor the first audience, but exposure and capacity differ.

Source: [Midpoint activity](activities/S13.md). [M8 lecture notes](../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md)

## Slide 23: Evidence for the Comparison

- Average return differs from the next dollar’s return.
- The historical audience was selected.
- Access can matter independently of immediate revenue.

Identify what each statement supports before using it as a premise. Keep an observed fact, an illustrative condition, and a proposed interpretation distinct.

Source: [Midpoint activity](activities/S13.md). [M8 lecture notes](../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md)

## Slide 24: A Defensible Group Response

- Define the feasible allocations and marginal comparison.
- Identify the evidence missing from the return estimate.
- Defend a policy objective that addresses affected customers.

Develop one connected response: the decision, its supporting comparison, and the consequence of the chosen assumption. A diagram can expose the link that needs evidence.

Source: [Midpoint activity](activities/S13.md). [M8 lecture notes](../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md)

## Slide 25: The Strongest Challenge

- Would equal exposure change the apparent return?
- Who bears the cost while the firm learns?
- Which limited experiment or service floor is feasible?

Give the competing argument its strongest plausible form. Explain why it would change the recommendation, and identify the premise that must be examined.

Source: [Midpoint activity](activities/S13.md). [M8 lecture notes](../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md)

## Slide 26: Reasons for the Revised Decision

- Keep budget, capacity, and information constraints explicit.
- Compare marginal outcomes under plausible response curves.
- Explain the principle behind the distribution of opportunity.

An allocation can be commercially rational and still face a reasonable objection about access or experimental exposure. The proposed alternative must be feasible and its own burdens considered. A numerical optimum is conditional on the selected objective.

Source: [Midpoint activity](activities/S13.md). [M8 lecture notes](../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md)

## Slide 27: One Budget, Several Uses

Resources used for one objective are unavailable to another.

![A keeper allocates water from one reservoir among several garden channels.](assets/shared_reservoir.png)

**Image description:** A keeper allocates water from one reservoir among several garden channels.

Resources assigned to one use are unavailable to another. Compare marginal consequences and the people dependent on each use. The figures at the gate invite discussion of those claims. An orderly channel system leaves the justification of the allocation open. Ask which affected users remain outside that discussion.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 28: Time, Revenue, and Welfare Are Different Quantities

- Synthetic viewing block: 31 minutes in A; 69 in B.
- At half or twice B's revenue per minute, A earns 18.34% or 47.33% of total revenue.
- Removing A also requires a substitution counterfactual.

Tim Wu's Blind Spot discusses attention markets and the difficulty of analyzing exchanges without a monetary user price. A course application should measure time, control, and value rather than equate engagement with welfare. The original course calculation holds category B at one revenue unit per minute. A has no psychological or clinical interpretation. Under equal rates, removing A with zero, half, or full replacement by B gives revenue-loss shares of 31%, 15.5%, and zero. The published 31% self-control result is a model-implied change in use among selected adults (Allcott et al., 2022); it does not label minutes or estimate revenue from regret. Revenue effects require additional evidence about prices, ad load, and behavioral responses. M8 §8.2.5 contains complete runnable Python.

Source: ../01_Resources/49_Online_Engagement_and_Agency/REGRET_AND_COLLECTIVE_EXIT.md; (Wu, 2019), https://scholarship.law.columbia.edu/faculty_scholarship/2029/

## Slide 29: Investigation, Protection, and Remedy

- Investigation obtains information about a credible concern.
- Temporary protection limits exposure and specifies review.
- A remedy requires its applicable factual and legal predicates.

A pricing rollout leaves people exposed while uncertainty remains. Compare unrestricted deployment with a limited pilot, disclosure, review, and complete prohibition. The status quo can impose losses. Evidentiary burdens affect deterrence and useful conduct as well as classification errors (Kaplow, 2012). Specify the responsible authority, the people bearing each error, and conditions for revision. M8 §8.34.

Source: ../01_Resources/47_Evidence_Standards_and_Error_Costs/README.md

## Slide 30: Published Mechanisms Behind Continued Use

- Similar content sequences can sustain further viewing.
- Uncertainty can sustain repetition while reducing entry.
- Reward proximity can accelerate a chosen or imposed goal.

The sequence result depends on similarity and timing; identical content can satiate (Woolley and Sharif, 2022). Uncertain-reward findings concern experienced participants and immediate resolution, with initial entry declining in one study (Shen et al., 2019). The goal-gradient work includes an online music-rating task (Kivetz et al., 2006). These are mechanisms and boundary conditions, with no clinical diagnosis. M9 §9.71.

Source: ../01_Resources/49_Online_Engagement_and_Agency/README.md

## Slide 31: A Streak Can Become a Separate Goal

- A company report explicitly cites logged-streak research.
- An earlier company experiment raised retention.
- Fewer users met daily goals; aggregate learning time rose.
- Evaluate the learner’s purpose and authority to pause.

The 2023 company report cites the online 2022 version of the article published in a 2023 issue (Freeman et al., 2023; Silverman and Barasch, 2023). The historical experiment predates that article and does not establish adoption caused by it (Duolingo, 2020). The company-reported tradeoff separates retention, daily goal completion, and learning outcomes. M9 §9.72.1.

Source: ../01_Resources/49_Online_Engagement_and_Agency/README.md

## Slide 32: Whose Value Does Gamification Measure?

- Provider value includes completing client surveys.
- A game-performance proxy represents flow.
- Returning users define the analyzed population.
- Consumer purposes require their own evidence.

The market-research app study distinguishes game activity from business-serving survey activity and includes users accessing on at least two days (Paschmann et al., 2025). Its business question is narrower than consumer welfare. Simulated reward changes differ from a randomized redesign. The ontological objection concerns extending provider-value results into a sufficient justification of treatment. M9 §9.73.

Source: ../01_Resources/49_Online_Engagement_and_Agency/README.md

## Slide 33: Commercial Rewards Around Continued Viewing

- Hulu’s 2019 launch rewarded extended viewing with an ad benefit or offer.
- The deployment record leaves academic adoption unresolved.
- Preserve the benefit while assessing authority to stop.

The company launch establishes historical commercial reinforcement around binge viewing (Hulu, 2019). The viewing model uses Hulu records, but the launch does not establish use of that model (Schweidel and Moe, 2016). Fewer interruptions can benefit an intentionally long session. A proposed alternative lets a person retain a reward while pausing, subject to feasibility and cost assessment. M9 §9.72.2.

Source: ../01_Resources/49_Online_Engagement_and_Agency/README.md

## Slide 34: From Engagement Evidence to a Justified Action

Each connection requires evidence or a defended normative premise.

**Figure description:** A published mechanism and documented practice do not establish unwanted continuation by themselves. User purposes and outcomes support the consequence claim; affected persons’ reasons and alternatives support the action.

[Editable TikZ](../06_Lecture_Notes/figures/M09_engagement_evidence.tex)

A claim about clinical addiction requires appropriate clinical evidence. Ethical scrutiny of an overridden stopping instruction can begin before that threshold. A corporate citation supports a research connection without establishing harm or that the paper originated the feature. M9 §9.70.

Source: ../01_Resources/49_Online_Engagement_and_Agency/README.md

## Slide 35: Design Risk and a Reasonable Alternative

- EU notice, February 6, 2026: preliminary TikTok design findings.
- Compare a user-chosen boundary with unrestricted continuation.
- Retain beneficial uses of habit research and the strongest reply.

The European Commission notice concerns the DSA, including minors and vulnerable adults; its preliminary findings do not prejudge the investigation. It supplies no final liability determination or paper-specific causation (European Commission, 2026). Three preregistered smartphone-reduction trials provide a beneficial application of habit insights (Somasundaram et al., 2025). Compare individual reasons, feasible alternatives, and evidence under the argument in M9 §9.74 (Scanlon, 1998).

Source: ../01_Resources/49_Online_Engagement_and_Agency/README.md

## Slide 36: Reasons for Honoring a Stopping Instruction

Defend the factual and normative premises, then compare objections.

**Figure description:** Evidence about an overridden instruction and a feasible alternative combines with a principle of revocable authority. Comparison of affected people’s objections leads to a conditional ought conclusion and revision.

[Editable TikZ](../06_Lecture_Notes/figures/M09_engagement_reasons.tex)

State the principle permitting a firm to override a boundary for revenue and compare it with user-directed continuation. A time-limited user, an entertainment user, and a worker or creator occupy different positions. Scanlonian justification examines reasons for rejecting principles. It is not a vote or a weighted sum of engagement. A Kantian assessment examines the maxim and the person’s capacity to set ends.

Source: M9 §9.47. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 37: An Antitrust Case Needs a Specified Mechanism

- Section 1: evidence of agreement beyond parallel pricing.
- Section 2: monopoly power and exclusionary conduct.
- Match the injury and counterfactual to the challenged conduct.

A paper’s method or a model’s softening of competition does not establish a violation. In a hypothetical shared-pricing case, contracts, confidential inputs, overrides, and discount restrictions help distinguish coordination from independent decisions. Twombly concerns plausible agreement; Trinko explains why monopoly pricing alone is insufficient. Robinson–Patman’s commodity-sales scope does not generally cover recruitment services or movie admissions.

Source: https://www.law.cornell.edu/supct/html/05-1126.ZO.html https://www.law.cornell.edu/supremecourt/text/02-682 ../01_Resources/16_AI_Experimentation_and_Pricing/ANTITRUST_AND_REASONS.md

## Slide 38: Antitrust Proof and Reasons Owed to People

A remedy needs attributable injury, a feasible alternative, and justified treatment of affected people.

**Figure description:** One branch identifies legal elements and evidence. A second compares burdens and reasons. Both inform a remedy that preserves independent forecasting while ending a proved restrictive arrangement.

[Editable TikZ](../06_Lecture_Notes/figures/M09_antitrust_reasons.tex)

Scanlonian reasoning can explain why independent alternatives matter and why sanctions require reliable attribution. The firms’ workers, owners, and customers also have reasons to reject unsupported accusations. Courts do not apply contractualism as the antitrust test. Moral standing includes people excluded from purchases and can extend beyond a legally actionable claim.

Source: ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 39: A Budget Model Needs a Demand Explanation

- Media spending can respond to expected demand.
- Seasonal controls need a substantive role.
- Distinguish prediction from an incremental-return claim.

A marketing-mix model can fit sales while attributing a common demand change to media. A credible allocation requires a counterfactual interpretation of the spending response.

Source: Marketing Analytics Lecture Notes. [M8 lecture notes](../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md)

## Slide 40: A Budget Decision Under Response Uncertainty

- Compare allocations under plausible response curves.
- Identify which channel choice changes first.
- Use learning when the decision is sensitive.

An apparently precise optimum can depend on an uncertain curve outside observed spending. Sensitivity identifies the information worth acquiring and the scope for a reversible allocation.

Source: Marketing Analytics Lecture Notes. [M8 lecture notes](../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md)

## Slide 41: A Profitable Action Can Exceed Capacity

- Service, inventory, and review time are constraints.
- A budget increase can shift the bottleneck.
- Evaluate the delivered customer outcome.

Optimizing a marketing input without its fulfillment constraint can increase demand the firm cannot serve. The resulting customer burden belongs in the objective and the implementation plan.

Source: Marketing Analytics Lecture Notes. [M8 lecture notes](../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md)

## Slide 42: An Allocation Can Change Access

- Compare the people reached by each policy.
- Distinguish average return from service availability.
- Explain why the proposed distribution is defensible.

A profit-maximizing repair or advertising rule can prioritize locations that already have alternatives. Geographic accessibility and need supply additional reasons that a revenue total does not represent.

Source: Marketing Analytics Lecture Notes. [M8 lecture notes](../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md)

## Slide 43: Learning Allocates Experimental Exposure

- Some customers receive uncertain actions.
- Track their burdens during learning.
- Define stopping and escalation conditions.

An adaptive policy changes who bears risk while the system learns. Accurate estimation of its reward does not settle whether the exposure and stopping rules are justified.

Source: Marketing Analytics Lecture Notes. [M8 lecture notes](../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md)

## Slide 44: When Should Measurement Continue?

- Name the decision improved and the work displaced.
- Compare benefits, gaming, and feasible alternatives.
- Assign responsibility and a trigger for revision.

Continuation requires new evidence about the objective and the measurement system. The ten-item checklist considers usefulness, additional measures, alternatives, audience, acquisition costs, management purpose, participation, goal diversion, and limits, alongside how people respond to measurement (Muller, 2018, chapter 16, pp. 177–183). For a complaint dashboard, compare use for diagnosis with use for bonuses. Internal monitoring can carry high stakes, and external scrutiny can expose failures. Retain commercial and customer outcomes, including evidence that challenges the chosen objective. A useful measure may justify its costs despite foreseeable gaming; alternatives relying on discretion also need scrutiny. The decision may retain, simplify, change the use of, or discontinue the measure. Specify who can investigate and correct the record. The optional LLM extension develops the complete checklist outside the existing session discussion. M8 §8.34.3.

Source: M8 §8.34.3; Muller (2018), pp. 177–183. ../07_Labs/Evidence_Standards/METRICS_AND_MISSED_HARM.md

## Slide 45: Policy Discussion

- What changes when the recommender learns during the experiment?
- Which outcome measures the customer's stated goal?
- How much uncertainty in response slopes would change the budget?

A robust decision states the learning rule, target outcome, and support for the response function. The best numerical optimizer cannot supply those definitions.

Source: M8, Section 8.7, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md
