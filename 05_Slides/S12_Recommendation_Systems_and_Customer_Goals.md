# Recommendation Systems and Customer Goals

By Nathan Yang

Session 12. M7. 170 minutes.

[PDF](S12_Recommendation_Systems_and_Customer_Goals.pdf) | [LaTeX](S12_Recommendation_Systems_and_Customer_Goals.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Define candidate generation, scoring, and ranking.
- Evaluate top-k recommendations on an appropriate history and denominator.
- Compare relevance, novelty, customer goals, and explanation accuracy.

## Related Materials

- [M7. Prediction, Machine Learning, and Marketing Actions](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)
- [Recurring mHealth Examples](../03_Data_and_Code/mHealth/recurring_examples/README.md)
- [Synthetic Lecture Examples](../03_Data_and_Code/Lecture_Examples/README.md)
- [Ethics and Regulation in Marketing Analytics](../06_Lecture_Notes/ETHICS_AND_REGULATION.md)
- [Virtual Twins: Protocol and Recorded Model Outputs](../03_Data_and_Code/Virtual_Twins/README.md)
- [Regret and Collective Exit](../01_Resources/49_Online_Engagement_and_Agency/REGRET_AND_COLLECTIVE_EXIT.md)

[Midpoint activity: A Virtual Customer Whose Goal Can Be Erased](activities/S12.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Decision and conceptual comparison |
| 20–55 | 8–16 | Mechanism and evidence |
| 55–75 | 17–21 | Interpretation and competing explanations |
| 75–100 | 22–26 | A Virtual Customer Whose Goal Can Be Erased |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Application and substantive consequences |
| 140–170 | 37–45 | Justification, challenge, and decision |

## Slide 1: Recommendation Systems and Customer Goals

Marketing Analytics. By Nathan Yang.

## Slide 2: Which Options Are Offered?

Ranking begins with the alternatives a system makes available.

![A reader considers several scrolls while an attendant selects a few from a large library.](assets/recommendation_library.png)

**Image description:** A reader considers several scrolls while an attendant selects a few from a large library.

A recommendation begins with the options made available. Accurate ranking within a restricted selection can still omit a useful alternative. The reader has purposes that the attendant must learn. Ask how the reader can seek an omitted work, decline the selection, or revise the request.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: A Returning-Customer Decision

- An mHealth user returns to log a meal.
- The system chooses among eligible categories using earlier histories.
- The objective may include familiar relevance and a stated variety goal.

The next logged basket differs from the next item row. A basket can contain several relevant categories. Availability and the customer's goal constrain which recommendations are useful.

Source: M7, Section 7.15, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 4: The Candidate Set

- Candidate generation determines what can be recommended.
- Scoring compares eligible items using current information.
- Ranking chooses order and applies list constraints.

A strong ranking model cannot recover an item excluded during candidate generation. Evaluation must retain the candidate-set definition as well as the ranked output.

Source: M7, Section 7.10, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 5: Ranking Begins with the Available Options

A ranking metric evaluates only the candidates it receives.

**Figure description:** The catalog passes through availability and permission filters, then a customer-goal restriction, before ranking. Excluded candidates are shown below.

[Editable TikZ](figures/S12_candidates.tex)

A recommender can rank its candidates correctly while omitting a useful alternative. Examine availability, eligibility, and customer-selected restrictions before comparing scoring models. Record the candidate set with the result.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 6: Availability is Part of the Choice Set

- Stock, eligibility, and delivery affect feasible options.
- A previously popular item may be unavailable now.
- Evaluate the list customers actually receive.

A recommendation metric based on an unconstrained catalog can overstate usefulness. Match the candidate set to the deployment time and the customer’s circumstances.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 7: An Unobserved Click Has Several Explanations

- The customer may never have seen the item.
- The item may have been irrelevant or unavailable.
- Record exposure before treating absence as dislike.

Implicit-feedback data combine opportunity and response. A negative sampling rule supplies an analytical convention; its interpretation depends on how exposure was generated.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 8: Recommendation Models

- Content models compare item attributes and customer histories.
- Collaborative models learn patterns across customers and items.
- Popularity and personal-frequency rules provide useful baselines.

A content model can help with new items that lack interactions. A collaborative model benefits from shared behavior but faces cold-start and selected-exposure problems.

Source: M7, Section 7.10, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 9: Histories Must Precede the Basket

mHealth evaluation freezes histories and candidate sets at the forecast origin.

**Figure description:** Training histories precede validation and test baskets. Later outcomes do not define candidate eligibility or tune the final model.

[Editable TikZ](../06_Lecture_Notes/figures/M07_mhealth_timing.tex)

Returning-user prediction uses each user's earlier history while holding out later baskets. Holding out complete users instead evaluates performance for new users.

Source: M7, Section 7.15.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 10: Recall Among Relevant Categories

Let $L_i$ be the top-k list and $B_i$ the categories in the next observed basket.

$$
\operatorname{Recall@k}_i=\frac{|L_i\cap B_i|}{|B_i|}
$$

The denominator is the number of relevant basket categories for that user-event.

Report how empty baskets and unavailable categories are handled. Average per event or per user according to the target population, and retain the chosen weighting rule.

Source: M7, Section 7.11, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 11: Position Matters

Discount lower-ranked relevant items when their positions affect exposure.

$$
\operatorname{DCG@k}=\sum_{r=1}^{k}\frac{2^{\mathrm{rel}_r}-1}{\log_2(r+1)}
$$

NDCG divides by the best attainable DCG for the same relevance labels.

NDCG depends on the candidate set and relevance definition. Unobserved engagement is not necessarily a negative preference label because exposure is selective.

Source: M7, Section 7.11, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 12: Basket Associations

- Support counts how often items occur together.
- Confidence conditions on the antecedent item.
- Lift compares confidence with the consequent's marginal prevalence.

Positive lift describes items appearing together more often than their marginal frequencies would imply. Common meal occasions or other shared causes can generate that pattern without a response to recommendation. Evaluation on later baskets assesses whether the association persists, while an intervention requires evidence about its effect on purchases.

Source: M7, Section 7.17, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 13: Lift Changes the Baseline Comparison

mHealth basket rules use distinct baskets and future validation.

**Figure description:** The chart compares rule confidence with a marginal-prevalence benchmark. Common items can have high confidence with little lift.

[Editable TikZ](../06_Lecture_Notes/figures/M07_basket_lift.tex)

Counting item rows instead of distinct baskets changes the denominator and can inflate associations through repeated entries.

Source: M7, Section 7.17, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 14: Association and the Popularity Baseline

- A frequent item can co-occur with many baskets.
- Compare joint purchase with its baseline frequency.
- Ask whether the association informs a useful action.

Lift rescales co-occurrence relative to marginal frequencies. A large lift for a rare pair can still have little reach. Evaluate both the comparison and the size of the relevant population.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 15: A Customer Can Reject an Objective

- A click may reflect curiosity or obligation.
- An explicit goal can favor a different ranking.
- Allow the customer to revise or stop personalization.

The outcome a model predicts need not be the outcome the customer wants optimized. Control over the objective gives practical content to the claim that a system serves the user.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 16: A New Customer Has a Short History

- Use a transparent baseline when information is scarce.
- Ask for preferences only when useful and proportionate.
- Preserve an option to proceed without profiling.

A long inferred profile is not a prerequisite for every useful recommendation. Compare the additional information’s benefit with its collection burden and the availability of simpler alternatives.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 17: Position Changes the Chance to Respond

- High-ranked options receive more attention.
- Observed clicks mix preference with placement.
- Compare rankings under a defensible exposure design.

Position is part of the intervention. Evaluating click probabilities without accounting for placement can reward the existing exposure policy and conceal useful alternatives.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 18: Relevance and a Customer Goal

Combine relevance $s_j$ with a goal score $g_j$ using an explicit weight.

$$
v_j(\alpha)=(1-\alpha)s_j+\alpha g_j
$$

The scores need a comparable scale before the weight has a clear interpretation.

A goal score should reflect a defined customer objective and validated measurement. The weight does not become a preference estimate merely because a programmer sets it.

Source: M7, Section 7.12.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 19: Small Weight Changes Can Change the First Item

Synthetic item scores. Relevance and goal scores stay fixed.

**Figure description:** A ranks first at low goal weights, B in a middle range, and C at high weights. The maximizing item switches at crossings even though each score changes smoothly.

[Editable TikZ](../06_Lecture_Notes/figures/M07_goal_blend.tex)

A recommendation can be discontinuous in a tuning weight. Sensitivity analysis should report the ranking itself, not only smooth average scores.

Source: M7, Section 7.12.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 20: Does a Remembered Goal Affect the Choice?

Virtual-customer tests: change fictional ownership, memory, ability, or goals while preserving the comparison task.

Recorded forced-choice differences: eight matched pairs, except seven for 7B memory.

**Figure description:** Four component contrasts compare cancellation after changing ownership, store choice after changing memory, software choice after changing ability, and cancellation after removing a goal. Colors and marker shapes distinguish three pinned local models. The 7B memory comparison has seven valid pairs because one label score ties.

[Editable TikZ](../06_Lecture_Notes/figures/M07_twin_profile.tex)

The selected action differs across the four tests, so the vertical axis reports each specified paired indicator difference in percentage points. A zero difference can reflect ignored information, offsetting changes, or a weak probe. Interpret the profile with the basic-task and answer-order checks. No composite score or moral threshold follows.

Source: (Yoshizawa and Kanai, 2026). Original course experiment: [Virtual Twins](../03_Data_and_Code/Virtual_Twins/README.md). [M7 §§7.36.3–7.36.5](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md).

## Slide 21: The Record, the Choice, and the Person

- An earlier goal avoids recurring payments.
- The current offer adds a gift of 10 dollars and a monthly charge of 18 dollars.
- A generated acceptance leaves the customer’s authorization unresolved.

The scenario and dollar amounts are fictional. Cancellation forgoes the immediate gift and avoids future charges. Compare retention of the goal, its removal, a permanently free offer, and an irrelevant logo change. This creates the evidence comparison for the midpoint activity.

Source: (Yoshizawa and Kanai, 2026). Original course experiment: [Virtual Twins](../03_Data_and_Code/Virtual_Twins/README.md). [M7 §§7.36.3–7.36.5](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md).

## Slide 22: A Virtual Customer Whose Goal Can Be Erased

- A fictional customer has chosen to avoid recurring payments.
- The firm can retain that goal or remove it from its virtual customer.
- May generated approval authorize a monthly renewal costing 18 dollars?

State an initial judgment and identify the person who would bear the charge.

Source: [Midpoint activity](activities/S12.md). (Yoshizawa and Kanai, 2026). Original course experiment: [Virtual Twins](../03_Data_and_Code/Virtual_Twins/README.md). [M7 §§7.36.3–7.36.5](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md).

## Slide 23: Evidence for the Comparison

- Compare retained and removed goals with the same offer.
- Inspect format coverage, answer order, and arithmetic controls.
- Compare the permanently free offer with the irrelevant logo change.

Use the published outputs and protocol. Distinguish an observed model computation, an authored scenario, and a claim about a person.

Source: [Midpoint activity](activities/S12.md). (Yoshizawa and Kanai, 2026). Original course experiment: [Virtual Twins](../03_Data_and_Code/Virtual_Twins/README.md). [M7 §§7.36.3–7.36.5](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md).

## Slide 24: A Defensible Group Response

- Identify the changed field, action, and paired denominator.
- Explain what the model result supports.
- State the additional premise needed for authorization.

Develop a connected empirical and normative argument. A commercially useful forecast can leave the permissible action unresolved.

Source: [Midpoint activity](activities/S12.md). (Yoshizawa and Kanai, 2026). Original course experiment: [Virtual Twins](../03_Data_and_Code/Virtual_Twins/README.md). [M7 §§7.36.3–7.36.5](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md).

## Slide 25: The Strongest Challenge

- Could unchanged choices reflect an ignored record?
- Does a scripted control pass the same behavioral test?
- Could the person reasonably reject the editing rule?

The responsive software control uses explicit conditions; its success demonstrates why behavioral scores alone cannot establish selfhood. Consider a legitimate customer revision as an alternative to deletion by the firm.

Source: [Midpoint activity](activities/S12.md). (Yoshizawa and Kanai, 2026). Original course experiment: [Virtual Twins](../03_Data_and_Code/Virtual_Twins/README.md). [M7 §§7.36.3–7.36.5](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md).

## Slide 26: Reasons for the Revised Decision

- Preserve the customer’s objection in the record.
- Let the customer revise the goal and authorize any charge.
- Use model outputs within the task they actually support.

A customer may reconsider an earlier goal. The authority of that change comes from the person’s deliberation and authorization, not a firm-selected simulation. Discuss which evidence would change the group’s assessment.

Source: [Midpoint activity](activities/S12.md). (Yoshizawa and Kanai, 2026). Original course experiment: [Virtual Twins](../03_Data_and_Code/Virtual_Twins/README.md). [M7 §§7.36.3–7.36.5](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md).

## Slide 27: Respect the Customer’s Goal

A useful recommendation serves the destination the customer chooses.

![A direct garden path reaches an orange-marked bench; an ornate side path loops back toward the entrance.](assets/customer_destination.png)

**Image description:** A direct garden path reaches an orange-marked bench; an ornate side path loops back toward the entrance.

A system can maximize engagement while delaying the customer’s goal. Define success from the customer’s intended outcome and preserve the ability to choose a different route.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 28: Clicks Reflect Exposure as Well as Interest

Learning from selected exposure can repeatedly favor familiar options.

**Figure description:** Ranking determines displayed options, which affect clicks and the next model. Customer interest also affects clicks.

[Editable TikZ](figures/S12_feedback.tex)

An unclicked item may have been unseen. Evaluation should preserve exposure probabilities where available and examine variety, customer goals, and long-run outcomes. Feedback can amplify an early ranking advantage without proving superior customer value.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 29: Personalization Can Improve Consumer Welfare

- A ranking experiment found more search and purchasing.
- Its structural model estimated higher consumer surplus despite profit weighting.
- Separate experimental behavior from model-dependent welfare.

Welfare Effects of Personalized Rankings compares personalized rankings with uniform bestseller rankings. The claim here follows the verified publisher abstract; the final full text was not retrieved. Targeted Advertising as Implicit Recommendation supplies a theoretical counterpoint in which strategic targeting and endogenous prices alter welfare. Neither study establishes that all personalization helps or harms consumers. See M7 Section 7.21.

Source: https://doi.org/10.1287/mksc.2023.1441 and https://doi.org/10.1287/mksc.2023.0117

## Slide 30: Customer Control of Recommendations

- A customer can accept a suggested goal or reject it.
- Factual explanations should distinguish evidence from an inferred preference.
- Evaluate whether the interface respects a revised goal.

A nominal control that does not affect the recommendation can leave the customer unable to change the policy. A recommendation evaluation should record both the chosen setting and its implemented effect.

Source: ETHICS_AND_REGULATION.md, M7.

## Slide 31: A Copied Record Can Behave Differently

Virtual-customer tests: transfer an external record, then compare behavior after copying, rewording, or changing models.

Copying bytes, reconstructing meaning, and changing models are separate comparisons.

**Figure description:** A saved record branches into exact copying, paraphrased reconstruction, model migration, and different subsequent offers. Action agreement and identity reports remain separate outputs.

[Editable TikZ](../06_Lecture_Notes/figures/M07_twin_continuity.tex)

The experiment transfers external records, with no transfer of learned weights or experience. Restoring the original record checks repeatability in the same stateless implementation. Reworded records and another model can change behavior even when declared fields match.

Source: (Yoshizawa and Kanai, 2026). Original course experiment: [Virtual Twins](../03_Data_and_Code/Virtual_Twins/README.md). [M7 §§7.36.3–7.36.5](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md).

## Slide 32: An Immediate Click and a Later Judgment

- Measure the prior purpose, current enjoyment, and later regret.
- A later report can reflect new information or pressure.
- Explain which evidence governs the recommendation.

A click may coexist with dissatisfaction or a wish that a different desire guide conduct. A second-order volition concerns which desire becomes effective (Frankfurt, 1971, pp. 8–10). A welfare ranking needs reasons for privileging particular choice situations (Bernheim and Rangel, 2009). Follow the original eligible population and distinguish deliberate revisions from repeated pressure to override a limit. M5 §5.29.1; M9 §9.46.1.

Source: ../01_Resources/49_Online_Engagement_and_Agency/REGRET_AND_COLLECTIVE_EXIT.md

## Slide 33: Useful Variety and Irrelevant Variety

- Diversity can expand the set of encountered options.
- Irrelevant variety can make choice harder.
- Evaluate variety against the customer’s purpose.

A diversity statistic requires a representation of similarity. Its increase is not automatically a welfare improvement. Explain which omitted alternatives become available and why they matter.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 34: Ranking and Probability Are Different Outputs

- A ranking orders candidates.
- A calibrated probability quantifies a particular event.
- Capacity decisions can require both.

Two models can preserve the same ranking while predicting very different probabilities. A service or stock decision needs calibration on the relevant population, while an ordinal ranking metric may not reveal that difference.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 35: A Policy Comparison with Common Exposure

- Define the people eligible for both policies.
- Record which items each policy could show.
- Account for unsupported actions before estimating value.

Offline policy evaluation requires information about the exposure process and sufficient support. A policy that recommends never-observed actions cannot obtain their outcomes from the same log without additional assumptions or data.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 36: The Test Basket Comes Later

- Build histories before the held-out basket.
- Fit transformations on training observations.
- Evaluate familiar and new customers separately when needed.

A model that uses the outcome basket to define the customer profile leaks the answer into the test. Align every transformation with the forecast origin.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 37: A Stated Preference and a Recorded Purchase

- Both observations have a production process.
- Compare the options, information, and constraints.
- Explain why one informs the proposed intervention.

Neither stated preference nor recorded purchase automatically supplies a complete welfare measure. Their value depends on the question and the conditions under which the response was produced.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 38: Leaving Alone and Leaving Together

- Leaving while peers remain can impose a social cost.
- Compare the same horizon and a specified network.
- A collective trap can coexist with consistent individual choice.

College-student experiments elicit individual and conditional collective deactivation valuations (Bursztyn et al., 2025). The inspected 2024 author version concerns four weeks and participating students at a university, with collective implementation conditional on recruitment. It does not implement a worldwide ban. Preserving access to contacts can address a different burden from individual stopping controls. Specify substitution and interference when evaluating an alternative. M8 §8.2.4; M9 §9.46.2.

Source: ../01_Resources/49_Online_Engagement_and_Agency/REGRET_AND_COLLECTIVE_EXIT.md

## Slide 39: Permission to Use a History

- Explain the data used and its purpose.
- Distinguish inferred interests from stated goals.
- Make withdrawal operationally effective.

Permission concerns the use of information, not only its predictive contribution. A history collected for one service may require a separate justification for another targeting purpose.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 40: Four Questions About a Virtual Customer

Prediction, representation, authorization, and artificial moral standing need separate support.

**Figure description:** A two-by-two diagram assigns a distinct evidential or philosophical requirement to each question. It does not arrange the questions as stages on a single scale.

[Editable TikZ](../06_Lecture_Notes/figures/M09_twin_representation.tex)

The experiment evaluates computations on supplied records. Real-person prediction needs human outcomes. Consent needs the affected person’s authorization. Whether an artificial system itself has morally relevant interests remains a disputed philosophical question.

Source: (Yoshizawa and Kanai, 2026). Original course experiment: [Virtual Twins](../03_Data_and_Code/Virtual_Twins/README.md). [M7 §§7.36.3–7.36.5](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md).

## Slide 41: A Food Recommendation and a Health Claim

- Recorded food names support a defined retrieval task.
- Nutrition goals require suitable measures and inputs.
- A better ranking alone does not establish better health.

The mHealth examples distinguish recorded logging, dietary inference, and a health outcome. A useful recommendation needs evidence for the claim actually offered to the customer.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 42: An Explanation the Customer Can Challenge

- Name the feature or goal that affected the ranking.
- Describe a feasible alternative.
- Allow a correction of the underlying record.

An explanation should expose a consequential choice rather than merely restate a high score. The customer’s ability to correct or reject the premise helps make that explanation useful.

Source: Marketing Analytics Lecture Notes. [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 43: A Choice Procedure Can Change Renewal

- A direct offer and an offer preceded by questions can produce different choices.
- The customer still makes the final selection.
- An independent value measure determines whether an additional renewal benefits that customer.

Questions, defaults, or retention prompts can precede a fixed target decision. The welfare comparison depends on consumer values, stable response probabilities, and the procedure set. A renewal increase alone does not establish either benefit or harm.

Source: M8, Section 8.14, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 44: Same Renewal, Different Customer Intent

Subscription renewal: both synthetic populations renew at the same rate, but unwanted renewals differ.

Synthetic populations: 1,000 customers each, one renewal month.

**Figure description:** A and B each have 900 billed customers. A contains 880 wanted and 20 unwanted renewals; B contains 600 wanted and 300 unwanted renewals. Both have 100 not billed.

[Editable TikZ](../06_Lecture_Notes/figures/M09_retention_intent.tex)

Intent is stipulated before billing. All-customer unwanted shares are 2% and 30%; among billed customers they are approximately 2.22% and 33.33%. These populations do not estimate a treatment effect or monetary welfare. Run evaluate_retention.py; full source is in Section 9.5. Missing intent stays unknown.

Source: Marketing Dialectics, §9.5. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 45: Recommendation Discussion

- Which relevant item was excluded before scoring?
- Whose goal determines the ranking weight?
- What evidence would show improved customer experience?

The full policy includes eligibility, ranking, explanation, and updates after use. A useful evaluation identifies which component changed.

Source: M7, Section 7.12, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md
