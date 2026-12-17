# Prediction, Evidence, and the Authority to Act

By Nathan Yang

A seller considering personalized prices needs a prediction of purchases, an account of how prices change those purchases, and reasons for imposing the resulting terms. A successful calculation can contribute to this decision while leaving another premise unresolved. The relevant assessment follows each transition from a recorded outcome to a claim about customers and then to a principle of use.

## Selected Reading

Features and targets encode measurement choices. Additional observations can improve prediction of an inadequate target. Statistical stability under resampling does not establish causal assumptions. In a constructed feedback-control example, more accurate state measurement increases sensitivity to model mismatch. Actions can also change the population and relationships supporting a forecast (Hardt and Recht, 2022, public version compiled June 8, 2026).

| Reading | Public-Version Pages | Question for Discussion |
| --- | --- | --- |
| [Measurement](https://mlstory.org/features.html) | 50–51 | What procedure connects a record to its intended construct? |
| [Lessons from Measurement](https://mlstory.org/data.html) | 173–175 | What would validate the interpretation of the target? |
| [Limitations of Causal Inference in Practice](https://mlstory.org/causal-practice.html) | 215–217 | Which assumptions need substantive evidence beyond statistical stability? |
| [The Limits of Learning in Feedback Loops](https://mlstory.org/rl.html) | 261–266 | Which modeled relationships must remain reliable after action? |
| [Epilogue](https://mlstory.org/epilogue.html) | 268–271 | How might the decision alter the evidence supporting it? |

The feedback example establishes a possibility under specified linear-system assumptions. Its marketing use below is an analogy; no pricing instability is estimated. The causal discussion also considers successful observational work. Source criticism therefore preserves the conditions under which a method provides dependable evidence.

## Trace the Claim to the Decision

Consider the hypothetical statement: “Our personalized-pricing model predicts purchases accurately, passes robustness checks, and increases estimated consumer surplus; therefore the policy benefits customers.” These are invented claims for assessment, with no underlying firm or dataset. The statement combines several comparisons whose evidential requirements differ.

| Transition | Evidence or Reason Needed in This Hypothetical Case |
| --- | --- |
| Recorded purchase to willing continuation | Timing of offers, cancellation requests, available alternatives, and the meaning of the recorded choice |
| Accurate purchase prediction to the effect of a price change | The assignment process, support for relevant prices, competing causes, and the intended intervention |
| Estimated responses to consumer surplus | A defended welfare interpretation, outside options, constraints, and relevant unpriced consequences |
| Average surplus to the position of an affected person | Distribution of burdens and benefits, including excluded customers and unresolved individual effects |
| Favorable modeled outcome to permission | Competing principles, feasible alternatives, personal objections, and a route to review |
| Historical validation to continued use | Evidence about behavioral adaptation, selection into later records, and changes in the policy or environment |

Each successful check should retain its force. Verified arithmetic supports the computed result. A well-designed experiment can support its causal contrast. Neither fact makes an unsupported transition disappear. **Rigor is juked when a valid answer to a narrow technical question acquires authority over a broader decision without the additional evidence and reasons that decision requires.** An allegation of deliberate manipulation requires separate evidence about conduct and intent.

The existing [conditional-pooling comparison](../../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/METHOD_CROSSWALK.md) makes the distinction concrete. Its average estimation error improves, while detection changes under the chosen posterior rule. Actual false flags also change, and matching their rate restores equal detection. The institutional question concerns how the result is used to decide whether a possible burden receives investigation. A criticism that suppresses the calibration result would itself misrepresent the evidence.

## Statements, Conduct, and Audience

In the [interview and investor-call comparison](../../03_Data_and_Code/Earnings_Calls/INTERVIEWS_AND_INVESTOR_CALLS.md), a coded passage first measures a statement made in a particular setting. Interpreting it as a pricing practice requires evidence about timing, implementation, and the speaker's access to the decision. Interpreting it as an audience response additionally requires a comparison that addresses differences in firms, periods, prompts, and disclosure conditions.

Suppose an executive describes cost pressure in an interview and pricing power in an investor call. Both statements could be accurate, refer to different products, or reflect different emphasis. Students should preserve these explanations and identify records that discriminate among them. Label agreement among coders concerns the classification procedure; it does not independently corroborate the practice. The current anonymous interview evidence cannot be paired with identified issuers, and the fixed call corpus begins later. These restrictions remain part of the interpretation.

## Policy Changes and Later Validation

Suppose a subscription service gives retention discounts to customers with high predicted cancellation risk. Next month's retained customers are partly selected by that intervention. Comparing forecast error only among retained accounts can conceal performance for people who left. A useful evaluation fixes the eligible population at the decision date, retains outcomes for all eligible groups where observable, records the offer policy, and distinguishes the prediction target from the intervention's effect.

The optional advanced question is whether a more accurate risk score would improve this policy if the assumed response to a discount were wrong. Specify which component improves and which remains misspecified. A strong answer can defend the improved predictor while recommending a different action rule, a prospective comparison, or limits on exposure. No general claim that accuracy causes harm follows from this hypothetical case.

## Course Placement and Practice

Use M2 §2.33.8 for records and constructs, M6 §6.59.1 for checks and causal premises, M7 §7.1.4 for policy-dependent validation, and M9 §9.94.5 for the Scanlonian comparison. The [25-minute optional exercise](../../07_Labs/Evidence_Standards/PREDICTION_TO_PERMISSION.md) includes staged LLM prompts, a claim-transition table, the strongest defense, and a revision condition. The [Scanlonian Audit instructions](../60_Marketing_Science_Scanlon_2020_2025/AUDIT_WITH_LLM.md) apply the same table to an individually verified paper.

## Source, Version, and Access

Hardt, Moritz, and Benjamin Recht (2022). *Patterns, Predictions, and Actions: Foundations of Machine Learning*. Princeton University Press. The [authors' website](https://mlstory.org/) requests citation of this print edition. The downloaded [public PDF](https://mlstory.org/pdf/patterns.pdf) uses the subtitle *A Story About Machine Learning* and reports a June 8, 2026 compilation date. Its printed pages are ten below the one-based PDF page numbers. The print edition's pagination was not checked.

The inspected scope is the named sections and their qualifications, not a complete reading or replication of the book. Catalog V20 records the local copy, hash, access date, and license. The unchanged source remains in the ignored local reading library. Public course files contain original commentary and links. The license is CC BY-NC-ND 4.0; no modified source edition is distributed. The pricing and interview applications are original course analysis.
