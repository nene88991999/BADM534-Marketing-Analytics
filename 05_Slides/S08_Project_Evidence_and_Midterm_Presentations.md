# Project Evidence and Midterm Presentations

By Nathan Yang

Session 08. M1-M5. 170 minutes.

[PDF](S08_Project_Evidence_and_Midterm_Presentations.pdf) | [LaTeX](S08_Project_Evidence_and_Midterm_Presentations.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Connect a managerial decision to a defensible analytical comparison.
- Explain a data assessment, model choice, and consequential uncertainty.
- Provide evidence-based feedback on an analysis.

## Related Materials

- [Course Map](../COURSE_MAP.md)
- [Lecture Notes](../06_Lecture_Notes/README.md)
- [Data and Sample Code](../03_Data_and_Code/README.md)
- [Philosophical Arguments and Stakeholder Reasons](../07_Labs/Philosophical_Arguments/README.md)

[Midpoint activity: A Recommendation Under Peer Scrutiny](activities/S08.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Decision and conceptual comparison |
| 20–55 | 8–16 | Mechanism and evidence |
| 55–75 | 17–21 | Interpretation and competing explanations |
| 75–100 | 22–26 | A Recommendation Under Peer Scrutiny |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Application and substantive consequences |
| 140–170 | 37–45 | Justification, challenge, and decision |

## Slide 1: Project Evidence and Midterm Presentations

Marketing Analytics. By Nathan Yang.

## Slide 2: Supply the Missing Premise

A calculation supports a recommendation only with a justified inference.

![An incomplete stone arch rests on temporary support; its missing keystone lies nearby.](assets/missing_premise.png)

**Image description:** An incomplete stone arch rests on temporary support; its missing keystone lies nearby.

State the premise connecting a calculated result to the recommended action. Predictive accuracy alone does not establish customer benefit, causal effectiveness, or permission to act.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: A Proposal Begins with a Decision

- Identify the person or institution choosing.
- Specify the feasible alternatives and horizon.
- State whose outcomes the choice changes.

A clear decision makes the evidence requirement concrete. A broad topic such as engagement is insufficient until the proposal identifies an action and a comparison.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 4: A Decision and Its Evidence

- State the action a manager can change.
- Define the outcome, population, and horizon.
- Identify which evidence could change the proposed action.

A presentation should make the decision assessable without requiring the audience to reconstruct the analyst's workflow. A precise unresolved question is useful when the current evidence does not yet support an action.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 5: A Traceable Data Table

- Name the original unit and the analysis unit.
- Reconcile rows and totals through joins and restrictions.
- Show one manually checked record or aggregate.

A source-to-output assessment distinguishes data processing choices from modeling choices. An unexplained change in the population can dominate a later coefficient or chart.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 6: The People Behind the Rows

- Define the eligible population.
- Explain how an action becomes a record.
- Identify who is absent from the analysis.

The population in a recommendation should agree with the denominator in its calculations. Excluded people may bear consequences even when their records are unavailable.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 7: The Information Available at the Decision

- Place collection, choice, and outcomes on a timeline.
- Exclude later information from a historical forecast.
- Distinguish announcement from economic exposure.

Timing identifies which information can support an action and which event begins exposure. A convenient timestamp can otherwise change both the target and the apparent performance.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 8: A Result the Audience Can Interpret

- Name the unit, denominator, and comparison.
- Translate the magnitude into the decision’s scale.
- Keep counts distinct from probabilities and money.

A correct number without its denominator invites an unsupported interpretation. The audience should be able to say what an increase means for a customer or a feasible action.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 9: The Claim Determines the Required Support

A recommendation often combines several claims with different premises.

**Figure description:** Four parallel rows map descriptive, causal, welfare, and moral claims to their supporting evidence or reasons.

[Editable TikZ](figures/S08_claims.tex)

Separate a proposal into the claims it actually uses. A precise descriptive pattern can motivate investigation, while a causal assertion needs an assignment argument. Customer benefit and permission require further premises even when the effect is established.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 10: Evidence Categories

- Descriptive patterns summarize observed records.
- Prediction evaluates outcomes on held-out observations.
- Causal estimates require a justified counterfactual comparison.
- Scenarios calculate consequences under imposed inputs.

These categories can appear in the same project. Each claim should retain the qualifications appropriate to its evidence.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 11: A Competing Explanation with Consequences

- Describe another process consistent with the pattern.
- Show how it changes the recommended action.
- Identify evidence that would distinguish the processes.

A counterexample is useful when it preserves the stated premises and changes the conclusion. Changing the population or outcome silently produces a different question.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 12: The Method’s Contribution

- Explain what the method learns from the data.
- Identify the assumption doing the analytical work.
- State which part of the decision remains a judgment.

Method names do not establish an argument. Regression, clustering, and a randomized experiment each organize a different comparison. Explain why that comparison informs the chosen action.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 13: The Consequence of a Weighting Choice

- Specify whether customers, transactions, or locations receive equal weight.
- Link the weighting rule to the population of interest.
- Inspect who gains influence when weights change.

Weights determine whose observations dominate an aggregate. A technical rationale can support estimation while leaving the policy’s distributional consequences open to discussion.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 14: A Worked Presentation Case

- A paid-plan scenario has high predicted uptake.
- The underlying data contain food logging and no observed payments.
- The decision requires additional evidence on price, retention, and margin.

Observed logging can motivate a segmentation or interface decision, but projecting paid uptake from a hypothetical logit model requires additional behavioral assumptions. A stated-choice study or pilot could supply evidence about uptake and help assess whether the scenario is useful for the decision.

Source: M4, Section 4.11, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 15: An Interpretable Figure

- Use a comparison that answers the stated question.
- Label units, denominator, and uncertainty.
- State whether plotted quantities are observed, estimated, or imposed.

A figure should be independently readable. A chart of customer means and an interval for the overall mean require separate explanations of distribution and uncertainty.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 16: A Figure with One Consequential Comparison

- Make the comparison visible on a common scale.
- Identify the source of the displayed uncertainty.
- Explain the decision that could change.

An effective figure lets the audience inspect a mechanism or tradeoff. Multiple unrelated panels can conceal the claim rather than strengthen it. Keep detailed outputs in the accompanying material.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 17: A Reproducible Result and a Valid Premise

- Reconstruct the displayed number independently.
- Trace transformations back to observations.
- Examine whether the record supports the claimed object.

Reproduction verifies a calculation under its inputs. The record’s origin, selection, and meaning remain part of the argument. A reproducible result can still rest on an unsuitable outcome.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 18: A Reproducible Calculation

- Run from a clean session using documented inputs.
- Show a counterexample that checks a consequential choice.
- Keep complete code and results linked to the claim.

The most informative check is one that would fail under a plausible analytical error. Re-running identical code is useful but does not independently establish a valid interpretation.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 19: Uncertainty That Could Change the Decision

- Compare the interval with a consequential effect.
- Examine plausible changes in assumptions.
- Identify the people who bear the unresolved risk.

Sampling uncertainty and sensitivity to assumptions concern different sources of uncertainty. A recommendation should explain how each affects the action and who faces the consequences of error.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 20: The Person with the Strongest Objection

- Describe a concrete burden and the person facing it.
- Compare a feasible alternative.
- Explain the strongest reply without dismissing the burden.

An individual complaint supplies a reason for assessing a principle (Scanlon, 1998). The objection should concern an actual treatment or plausible burden, not an abstract dislike of the firm.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 21: A Claim Matched to Its Support

- State the supported descriptive or causal conclusion.
- Attach its consequential condition.
- Separate the recommendation’s ethical premise.

A focused claim is easier to assess because the audience can see where evidence ends and the judgment begins. Removing unnecessary qualifications should preserve the condition that determines validity.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 22: A Recommendation Under Peer Scrutiny

- A team recommends expanding an intervention because customers exposed to it spend more. The analysis uses a convenient recent sample and a model with high predictive accuracy.
- Which premise would you challenge before accepting the recommendation?
- Discuss in a small group and give one reason for your initial judgment.

A team recommends expanding an intervention because customers exposed to it spend more. The analysis uses a convenient recent sample and a model with high predictive accuracy.

Source: [Midpoint activity](activities/S08.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 23: Evidence for the Comparison

- Exposure was selected rather than randomly assigned.
- The dataset records purchases and observed customers.
- The recommendation also claims customers benefit.

Identify what each statement supports before using it as a premise. Keep an observed fact, an illustrative condition, and a proposed interpretation distinct.

Source: [Midpoint activity](activities/S08.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 24: A Defensible Group Response

- Separate the descriptive, causal, and welfare claims.
- Identify the weakest consequential premise.
- Propose one feasible improvement that could change the decision.

Develop one connected response: the decision, its supporting comparison, and the consequence of the chosen assumption. A diagram can expose the link that needs evidence.

Source: [Midpoint activity](activities/S08.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 25: The Strongest Challenge

- Can selection explain the spending difference?
- Who is absent from the observation roster?
- What would a customer reasonably object to even if the effect were positive?

Give the competing argument its strongest plausible form. Explain why it would change the recommendation, and identify the premise that must be examined.

Source: [Midpoint activity](activities/S08.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 26: Reasons for the Revised Decision

- A useful response repairs a specified inferential link.
- Retain the supported finding while revising an unsupported interpretation.
- Give the alternative action and condition for reconsideration.

Peer scrutiny should explain why a concern matters and what evidence would resolve it. A different method is useful only when it addresses the missing comparison. The resulting recommendation can be narrower without discarding the evidence that remains informative.

Source: [Midpoint activity](activities/S08.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 27: Preserve the Earlier Record

A correction should identify what changed and why.

![A translucent tracing sheet revises one joint in an ink drawing while leaving the original visible underneath.](assets/versioned_record.png)

**Image description:** A translucent tracing sheet revises one joint in an ink drawing while leaving the original visible underneath.

Preserve the earlier analysis, locate the changed observation or assumption, and explain its consequence for the decision. Traceability makes a correction available for independent scrutiny.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 28: New Evidence Can Change Different Parts of an Argument

A revision should identify which premise changed.

**Figure description:** New evidence can change measurement, an effect estimate, or a principle’s factual basis. Each route can alter the decision.

[Editable TikZ](figures/S08_revision.tex)

Preserve the distinction between revising evidence and changing the normative standard. A corrected denominator changes a descriptive claim. Evidence of a concealed burden can change the reasons for rejecting the proposed policy. State the affected premise directly.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 29: A Check That Could Fail

- Construct a duplicate, missing record, or timing error.
- Predict the result before running the program.
- Explain which assertion should detect it.

A useful verification case tests behavior under a plausible failure. A successful run on the original data alone gives little evidence about the transformation’s correctness.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 30: A Feasible Alternative to Deployment

- Consider a limited pilot, added review, or changed procedure.
- Identify the burden each alternative reduces.
- State its resource and information requirements.

Waiting is also an action with consequences. Compare feasible responses under the available evidence, preserving the distinction between investigating a concern and proving a causal allegation.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 31: A Customer-Outcome Evaluation

- Identify who benefits and who can bear a cost.
- State whether the optimized metric can conflict with customer value.
- Name the relevant jurisdiction and verify the rule's scope.

These questions organize an evidence discussion. They do not establish a graded assignment or replace the eventual project brief.

Source: ETHICS_AND_REGULATION.md.

## Slide 32: Evidence Beyond a Regression Table

- Use accounts and institutional records to examine mechanisms.
- Preserve context and contrary cases.
- Match each passage to the claim it supports.

Qualitative evidence can reveal an allocation rule or process that an outcome average conceals. It does not automatically measure prevalence or identify an average effect. Its value follows the question and analytical approach.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 33: A Substantive Response to Criticism

- Restate the objection accurately.
- Identify the evidence or premise it changes.
- Revise the recommendation when the objection succeeds.

A response should explain the inferential consequence. A repeated assertion of accuracy or rigor leaves a challenge to the objective or outcome definition unanswered.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 34: A Condition for Applying the Result Elsewhere

- Identify the changed people, alternatives, and institutions.
- Explain which mechanism should persist.
- Name the evidence needed in the new setting.

Transporting a result is an additional claim. A similar industry label is insufficient when information, choice sets, or contractual rights differ.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 35: Controls Need a Causal Role

Adjustment can remove confounding, remove a mechanism, or create selection.

**Figure description:** Four graphs compare a confounder, mediator, collider, and instrument-like predictor. Candidate controls are outlined in orange.

[Editable TikZ](figures/bad_control_paths.tex)

The role is defined relative to an intervention and outcome. Timing and predictive power alone do not justify adjustment. Competing graphs require institutional evidence. The pre-treatment collider and instrument-like examples show why simply retaining every early covariate is insufficient.

Source: ../01_Resources/44_Bad_Controls_and_Project_Exposure/README.md

## Slide 36: The Same Ranking Leaves Welfare Unresolved

Product choice: identical purchase probabilities and preference rankings can support different monetary valuations.

Same purchases and ranking: USD 4.80 gain or USD 4.90 loss per customer.

**Figure description:** Left: cumulative alternative-minus-baseline purchase changes of +5, −5, −5, and 0 percentage points across four rank cutoffs. Right: gains under value systems (100,2,1,0) and (100,99,98,0).

[Editable TikZ](../06_Lecture_Notes/figures/M04_ordinal_welfare.tex)

Synthetic one-product purchases have baseline probabilities (.40,.30,.20,.10) and alternative probabilities (.45,.20,.20,.15). Values are dollars per purchased product. The best and worst values and strict ranking agree across scenarios. Other burdens and prices are common; incremental procedure cost is zero. Expected values change from 40.80 to 45.60 in the first scenario and from 89.30 to 84.40 in the second. Independent checks and complete Python are in M4 §4.29.

Source: M4 §4.29. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 37: A Fitted Response Leaves Its Mechanism Open

Retail cheese sales: a constructed decomposition separates latent tastes from possible restrictions on choice.

An imposed restriction shift is offset by the latent taste distribution.

**Figure description:** Two decompositions preserve the mean observed response and every likelihood contribution. Both have log likelihood −124.520; neither supplies a measured restriction.

[Editable TikZ](../06_Lecture_Notes/figures/M04_heterogeneity_equivalence.tex)

The account data establish the fitted distribution. The taste-versus-restriction shifts are constructed. They show non-identification under this observation equation. Contracts, alternatives, or new variation could distinguish the mechanisms. A hypothetical harmful and harmless state with the same data distribution also have the same flagging probability under any data-only rule. No misconduct is measured in these accounts.

Source: M4 §4.31.2. ../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/README.md

## Slide 38: Follow the Cost into the Bill

Utility disclosures: trace data-center infrastructure spending through cost recovery to residential charges.

Each transition requires evidence appropriate to its institutional stage.

**Figure description:** Investment plans lead to recovery requests, then authorized charges and household bills. New-load revenue and protections can reduce the requested amount. Dashed arrows identify transitions requiring additional records.

[Editable TikZ](../06_Lecture_Notes/figures/M05_utility_evidence_chain.tex)

A smaller requested increase can coexist with a higher bill than today. Electricity supply procurement differs from construction recovery. Check the legal entity and customer class before connecting passages across documents. A statement at one stage does not establish all subsequent outcomes.

Source: M5 §5.27. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 39: From a Maxim to an Ought Conclusion

State the circumstance, action, and end.

**Figure description:** Universal law, respect for humanity, and reasonable rejection are distinct tests. Each feeds an explicitly justified obligation.

[Editable TikZ](figures/S14_maxims.tex)

A maxim should faithfully describe the actual rule of action (Kant, 1785, 4:400n, 4:421–429). Knowing misrepresentation, honest error, privacy protection, and sponsor suppression require different descriptions. Contractualist objections concern affected individuals and feasible alternatives (Scanlon, 1998, chapter 5).

Source: M9 §§9.63–9.65 and §9.84. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 40: Whose Loss Supplies a Reason?

Compare personal burdens and feasible alternatives before deciding who bears uncertainty.

**Figure description:** A human burden enters the comparison directly. A corporate loss first requires identifying its recipients and whether payments and operations remain fixed. The paths meet at an assessment of each person's reasons, then a justified response with accurate claims and review.

[Editable TikZ](../06_Lecture_Notes/figures/M09_human_burdens_and_corporate_losses.tex)

Moral agency, moral patiency, and legal personality answer distinct questions (Hess, 2013; Kelley, 2025). Corporate protections can rest on individual interests (Pasternak, 2017). Under the fixed-payment case, the remaining objection concerns shareholder surplus, with no additional hypothetical worker or supplier loss. Compare serious consumer burdens with each shareholder's actual complaint and legitimate expectations (Scanlon, 1998, chapter 5). Do not count the same loss twice as corporate harm and shareholder harm. Stronger corporate-standing accounts remain an objection to consider (Silver, 2019), but do not establish priority for profit over serious personal injury. Inverse power informs which harms remain difficult to detect; it does not choose the moral response. Records requests, reversible safeguards, accusations, and sanctions require different justifications. M9 §§9.83.1–9.83.4.

Source: ../01_Resources/45_Data_Truth_and_Norms/06_Corporate_Standing/README.md ; ../01_Resources/15_Marketing_Dialectics/07_Stakeholders_and_Reasons/README.md

## Slide 41: A Revision Decision

- Prioritize the error with the largest consequence for the action.
- Specify the additional data or comparison needed.
- Preserve a reproducible baseline for the revised analysis.

Examples include fixing a multiplied join, changing a leakage-prone split, or measuring actual contribution. These changes can matter more than polishing an already clear chart.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 42: Sensitivity and Next Steps

- Report how the action changes across plausible inputs.
- Identify the response or cost threshold that changes the preferred action.
- Select a feasible test that reduces consequential uncertainty.

A conditional recommendation becomes useful when it specifies the response or cost threshold at which the preferred action changes. A manager can then compare that threshold with plausible inputs.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 43: A Defensible Recommendation

- Choose an action under explicit conditions.
- State the strongest unresolved objection.
- Specify the evidence that would change the choice.

A recommendation should close with its practical consequence and a reason for revision. It need not repeat the full analytical inventory.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 44: Arguments and Reasons for Revision

A counterexample preserves the premises while challenging the inference.

**Figure description:** Five boxes connect claim definition, premises, a counterexample, assessment of the missing premise, and a revised conclusion. A dashed arrow returns to the claim.

[Editable TikZ](../06_Lecture_Notes/figures/M09_argument_revision.tex)

Use the same sequence on an AI-generated recommendation and on its criticism. Check each proposed counterexample against the actual premise. Label an invented scenario hypothetical. The final step names evidence or reasons that would change the conclusion. The longer argument record is optional practice, subject to applicable AI rules.

Source: M1 §1.20. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 45: Presentation Discussion

- What is the strongest supported claim?
- Which assumption most affects the decision?
- What evidence should be collected next?

Feedback should identify a concrete comparison or data requirement. A more complicated model is useful only if it addresses a stated limitation in the decision evidence.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)
