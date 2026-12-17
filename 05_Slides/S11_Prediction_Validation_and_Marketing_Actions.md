# Prediction, Validation, and Marketing Actions

By Nathan Yang

Session 11. M7. 170 minutes.

[PDF](S11_Prediction_Validation_and_Marketing_Actions.pdf) | [LaTeX](S11_Prediction_Validation_and_Marketing_Actions.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Match validation to deployment, prevent leakage, and distinguish numerical convergence from support for a future prediction.
- Compare ranking, calibration, prediction coverage, and decision costs.
- Assess representations and AI efficiency through explicit task populations, benchmark assumptions, and scoring rules.
- Explain how a decision threshold allocates errors and burdens.

## Related Materials

- [M7. Prediction, Machine Learning, and Marketing Actions](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)
- [Conformal Prediction: Data and Code](../03_Data_and_Code/Conformal_Prediction/README.md)
- [Anomaly Detection and Retail Diagnosis](../03_Data_and_Code/Anomaly_Diagnosis/README.md)
- [Inference Efficiency and Customer-Service Outcomes](../03_Data_and_Code/Inference_Efficiency/README.md)
- [Training Mixtures and Conditional Service Outcomes](../03_Data_and_Code/Training_Data_Mixtures/README.md)
- [Representation Quality and Customer Decisions](../03_Data_and_Code/Representation_Evaluation/README.md)
- [Virtual Twins: Protocol and Recorded Model Outputs](../03_Data_and_Code/Virtual_Twins/README.md)
- [Induction, Nuance, and Consumer Protection](../01_Resources/58_Abstraction_Institutions_and_Explanation/CASE_COMPARISON.md#repetition-induction-and-a-reason-to-investigate)
- [Nike, Zodiac, and Predictive Scope](../01_Resources/58_Abstraction_Institutions_and_Explanation/NIKE_AND_PREDICTIVE_SCOPE.md)
- [Causal Information and Individual Harm](../01_Resources/55_Identification_and_Consumer_Protection/CAUSAL_DESCRIPTION_GAP.md)
- [Human Calibration and Bias Restrictions](../01_Resources/31_Auxiliary_Data_and_Bias_Geometry/CALIBRATION_AND_ASSUMPTIONS.md)

[Midpoint activity: A Forecast Threshold and the People It Misses](activities/S11.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Decision and conceptual comparison |
| 20–55 | 8–16 | Mechanism and evidence |
| 55–75 | 17–21 | Interpretation and competing explanations |
| 75–100 | 22–26 | A Forecast Threshold and the People It Misses |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Application and substantive consequences |
| 140–170 | 37–45 | Justification, challenge, and decision |

## Slide 1: Prediction, Validation, and Marketing Actions

Marketing Analytics. By Nathan Yang.

## Slide 2: Forecast at the Decision Time

Use the information available before the outcome arrives.

![Crates and an order ledger are clear in a storehouse foreground; arriving boats are partly hidden in harbor mist.](assets/forecast_cutoff.png)

**Image description:** Crates and an order ledger are clear in a storehouse foreground; arriving boats are partly hidden in harbor mist.

Define the information available when the forecast is used. Future outcomes and later revisions belong outside the training features for that decision.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: A Service-Capacity Decision

- A team can review 100 customers each week.
- Predictions use information available before that week.
- The outcome and review benefit determine the useful metric.

A model selected on overall accuracy can fail to identify the cases that the team can help. The intervention value and the forecast are separate quantities.

Source: M7, Section 7.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 4: The Forecast Origin

- Features end before the decision time.
- The outcome window begins after the decision.
- Training labels must already be observable at fitting time.

A database extract can contain information that did not exist at the historical prediction origin. Store measurement windows or feature timestamps to make the information constraint verifiable.

Source: M7, Section 7.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 5: Validation Must Respect the Decision Date

Model selection and final evaluation use different outcomes.

**Figure description:** A forecast origin separates available information from later outcomes. Training and development occur before the decision; final evaluation uses held-out outcomes.

[Editable TikZ](figures/S11_validation.tex)

Time, customers, and locations can each define the deployment challenge. Separate model selection from final evaluation. A random row split can preserve neither time order nor customer independence.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 6: Validation Reproduces Deployment

The deployment population determines the appropriate holdout.

**Figure description:** Random rows, whole-customer holdouts, and later-period holdouts test different forms of generalization.

[Editable TikZ](../06_Lecture_Notes/figures/M07_splits.tex)

New-customer prediction requires separation by customer. Future prediction for returning customers requires separation in time. Some deployments require both.

Source: M7, Section 7.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 7: Selection on Development Accuracy

Synthetic independent chance predictions: 80 development cases per candidate.

**Figure description:** Expected selected development accuracy rises from 50% for one candidate to 56.49%, 60.40%, and 63.93% for five, twenty, and one hundred candidates. Expected fresh accuracy stays at 50%.

[Editable TikZ](../06_Lecture_Notes/figures/M07_repeated_selection.tex)

Each candidate has true accuracy one-half under the imposed independent Bernoulli model. The maximum development score increases with the number compared. Fresh test correctness is independent of selection. The program verifies the analytic expectation and simulates 2,000 repetitions with 200 test cases. Real prompt candidates can be correlated, so the magnitude is illustrative.

Source: Marketing Analytics Lecture Notes, M7 §7.20.

## Slide 8: Baselines and Model Families

- Compare with a constant probability or recent-history forecast.
- Logistic regression supplies a probability baseline.
- Trees represent conditional splits. Ensembles combine trees.

A complex model earns its place through performance on the intended held-out observations and decision costs. Training fit alone rewards flexibility.

Source: M7, Section 7.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 9: Logistic Prediction

Transform a linear index into a binary-outcome probability.

$$
\widehat p_i=\frac{1}{1+\exp[-(\beta_0+x_i^\top\beta)]}
$$

A coefficient changes log odds. Its probability effect depends on the starting point.

The same index change has a larger probability effect near the middle than near zero or one. Calibration should be evaluated on the deployment population.

Source: M7, Section 7.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 10: Preprocessing Belongs in Training

- Fit imputation, scaling, and vocabulary on training records.
- Choose model settings using validation data.
- Keep the final test sample separate from model selection.

Repeatedly choosing features from test performance turns that sample into validation data. A pipeline helps preserve the training-only boundary within cross-validation.

Source: M7, Section 7.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 11: Which Outcomes Chose the Group Label?

One synthetic group. Oracle purity and training-only prediction use different information.

**Figure description:** Two held-out nodes have outcome 0; the sole training node has outcome 1. All-label majority predicts 0, giving a test score of 2/2. Training-only majority predicts 1, giving a test score of 0/2. Full-group oracle purity is 2/3.

[Editable TikZ](../06_Lecture_Notes/figures/M07_graph_labels.tex)

GraCo max_acc chooses group majorities using all labels, then scores that assignment on each supplied mask. A test mask changes the scoring subset, not the labels used to choose the group constant. If the last node alone were the test subset in a separate split, the global assignment would score zero and the subset-optimal constant would score one. Masked global scores therefore need not be subset-specific ceilings. These three labels establish arithmetic, not an expected empirical gap.

Source: Marketing Analytics Lecture Notes, M7 §7.38. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md ../01_Resources/32_Graph_Coarsening/reference/metrics/structural.py

## Slide 12: The Origin of a Label

- UGC with alpha=None uses edge-label disagreement across all nodes.
- On a three-node path, changing only the held-out label changes alpha from 0 to 0.5.
- Choose preprocessing and settings using permitted training and validation information.
- Evaluate the final model on untouched outcomes and report class-specific errors.

This parameter illustration has training nodes 0 and 1 with labels 0,0 and held-out node 2. It is a distinct split from the preceding purity example. Edges are 0-1 and 1-2. The held-out label changes from 0 to 1. The sole training-training edge remains in agreement. STPGC defaults to train_val label guidance, with train_only and label_guide=False alternatives. The reviewed benchmark disables STPGC guidance but leaves UGC alpha at its default. Access to test-node features is distinct from using test-node outcomes. GraCo is inspected source; course programs use independent standard-library calculations.

Source: Marketing Analytics Lecture Notes, M7 §7.38. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md ../01_Resources/32_Graph_Coarsening/reference/algorithms/ugc.py

## Slide 13: Rare Purchases and Accuracy

| Quantity | Flagged | Not Flagged |
| --- | --- | --- |
| Purchases | 30 | 20 |
| No Purchase | 70 | 880 |

Synthetic population: 1,000 customers and 50 purchases.

Flagging 100 customers gives precision 30%, recall 60%, and accuracy 91%. Predicting no purchase for everybody gives 95% accuracy and finds no purchasers.

Source: M7, Section 7.5, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 14: Metrics and the Review Queue

- Precision: what fraction of reviewed cases are positive?
- Recall: what fraction of positives enter the queue?
- Calibration: do predicted probabilities match observed frequencies?

The appropriate contact fraction should match staff capacity. A ranking measure and a probability measure answer different questions. Neither by itself measures the causal effect of contacting a customer.

Source: M7, Section 7.6, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 15: Ranking Can Stay Fixed While Probabilities Change

A synthetic transformation squares initially calibrated probabilities.

**Figure description:** Squaring the scores preserves their order but changes the probability scale. Ranking performance can remain unchanged while expected counts become wrong.

[Editable TikZ](../06_Lecture_Notes/figures/M07_calibration.tex)

For q=p squared, the original outcome frequency p equals the square root of q. Expected contribution calculations need probabilities with the relevant interpretation.

Source: M7, Section 7.6, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 16: Identical Ranking, Different Probabilities

Synthetic customers and imposed scores: both models have AUC 0.803. Each plotted group contains 20 customers.

**Figure description:** Model A probabilities match group purchase shares on the diagonal. Model B retains the same order and ties but stretches low and high probabilities. Common axes run from zero to one.

[Editable TikZ](../06_Lecture_Notes/figures/M07_ranking_probabilities.tex)

The same 80 eligible customers have 36 purchases and 44 nonpurchases in one next-month window. Each can purchase at most once. Group calibration of Model A is imposed; no trained model or future performance claim is involved. No uncertainty interval is attached to this fixed constructed population.

Source: M7 Section 7.23. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 17: AUC Alone Does Not Set Inventory

| Quantity | Model A | Model B |
| --- | --- | --- |
| AUC | 0.803 | 0.803 |
| Brier Score | 0.175 | 0.21855 |
| Predicted Purchases | 36 | 40 |
| Observed Purchases | 36 | 36 |

Same 80 synthetic customers. Smaller Brier scores indicate less squared probability error.

AUC gives half credit to tied positive-negative pairs: 1272/1584 = 53/66 for both models. A strictly increasing score transformation preserves ordering. The sum of probabilities changes, making probability accuracy relevant to inventory. The Brier score is an overall probability loss, not solely a calibration measure. Purchase propensity does not identify a coupon effect.

Source: ../03_Data_and_Code/Statistical_Graphics/README.md https://warint.github.io/pystatlas/model-diagnostics/calibration-plot/

## Slide 18: The Same Prediction Can Support Different Actions

Evaluate the action rule and the population it changes.

**Figure description:** Three actions use different consequences even when a model supplies the same probability.

[Editable TikZ](figures/S11_decisions.tex)

A calibrated probability is information for a decision. Review capacity, false alarms, missed harm, and authority determine how it is used. A threshold selected only for classification accuracy can misallocate burdens when errors have unequal consequences. A retention offer can affect who remains subscribed and appears in later validation. Preserve eligibility at the decision date, offer assignment, and observed outcomes for customers who leave. An accurate cancellation forecast can coexist with an incorrect discount-response model. M7 §7.1.4 gives the hypothetical application. The optional feedback-control example is conditional; it supplies no general claim that better prediction harms customers (Hardt and Recht, 2022, chapter 12 and epilogue).

Source: M7 §7.1.4. [Prediction and action guide](../01_Resources/48_Statistical_Virtues_and_Ontology/PATTERNS_PREDICTIONS_AND_ACTIONS.md).

## Slide 19: A Cost-Based Threshold

Suppose false positives cost $C_{FP}$ and false negatives cost $C_{FN}$.

$$
p>\frac{C_{FP}}{C_{FP}+C_{FN}}
$$

With costs 1 and 9, the threshold is 0.10 under this simplified classification loss.

Correct classifications have zero cost in this example. Capacity constraints and different action effects require a richer decision model.

Source: M7, Section 7.7, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 20: Coupon Targeting Includes the Untreated Outcome

Synthetic probabilities and costs. High treated response can have negative incremental value.

**Figure description:** Customer A has treated purchase probability 0.80 and contribution -5.20 dollars. B has probability 0.30 and contribution 2.50 dollars under the stated coupon model.

[Editable TikZ](../06_Lecture_Notes/figures/M07_targeting.tex)

Contribution is 40 dollars, discount 5 dollars per treated purchase, and contact cost 2 dollars. Baseline probabilities are 0.78 and 0.15. Discount expense applies to purchases that would also have occurred without the coupon.

Source: M7, Section 7.8, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 21: Accuracy and Failure Costs

Constructed cases: pooled accuracy rises from 78% to 86%.

**Figure description:** Routine accuracy rises from 75% to 90% on eighty cases; consequential accuracy falls from 90% to 70% on twenty.

[Editable TikZ](../06_Lecture_Notes/figures/M07_upgrade_segments.tex)

Fourteen paired cases improve and six regress. Stipulated failure costs of one dollar for routine tasks and twenty dollars for consequential tasks give losses of sixty and 128 dollars. The additional four consequential failures outweigh the twelve avoided routine failures. These are constructed values, not measured model performance.

Source: M7 §7.22. ../03_Data_and_Code/LLM_Revalidation/README.md

## Slide 22: A Forecast Threshold and the People It Misses

- A service team chooses between models for detecting harmful billing errors. One has higher overall accuracy, while another identifies more affected customers but requires more manual review.
- Which threshold would you choose, and whose errors would that choice prioritize?
- Discuss in a small group and give one reason for your initial judgment.

A service team chooses between models for detecting harmful billing errors. One has higher overall accuracy, while another identifies more affected customers but requires more manual review.

Source: [Midpoint activity](activities/S11.md). [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 23: Evidence for the Comparison

- Most accounts have no harmful billing error.
- Accuracy weights correct decisions across all accounts.
- Missed harm and an unnecessary review have different consequences.

Identify what each statement supports before using it as a premise. Keep an observed fact, an illustrative condition, and a proposed interpretation distinct.

Source: [Midpoint activity](activities/S11.md). [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 24: A Defensible Group Response

- Specify the denominator for precision and recall.
- Choose an action threshold under the review constraint.
- Explain the reasons for the burden assigned to missed cases.

Develop one connected response: the decision, its supporting comparison, and the consequence of the chosen assumption. A diagram can expose the link that needs evidence.

Source: [Midpoint activity](activities/S11.md). [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 25: The Strongest Challenge

- Could a majority-class predictor look accurate while helping nobody affected?
- What happens when error prevalence changes?
- Which review alternative reduces both burdens?

Give the competing argument its strongest plausible form. Explain why it would change the recommendation, and identify the premise that must be examined. Ask whether another variable would distinguish the competing mechanisms or only describe the same history more closely. Name the evidence that would change the inference and the cost of waiting for it. Nike’s direct-channel comparison supplies an optional example of a decision that changes those conditions; identify the evidence needed to distinguish additional demand from channel substitution.

Source: [Midpoint activity](activities/S11.md). [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 26: Reasons for the Revised Decision

- Evaluate the review queue and the people left outside it.
- Report calibration and relevant subgroup outcomes.
- A threshold needs a defended consequence comparison.

Predictive metrics answer different questions. A model’s ranking, probability calibration, and deployment threshold each influence the queue. A moral argument about the missed customer cannot be replaced by the aggregate accuracy statistic.

Source: [Midpoint activity](activities/S11.md). [M7 lecture notes](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md)

## Slide 27: Act Under Uncertainty

The cost of an error matters alongside forecast accuracy.

![A clear foreground stream spreads into several faint, overlapping courses beside a grain store.](assets/prediction_spread.png)

**Image description:** A clear foreground stream spreads into several faint, overlapping courses beside a grain store.

A forecast distribution supports decisions about capacity, protection, or abstention. The chosen action depends on the losses attached to different outcomes and the coverage of the uncertainty statement. The painted waterways suggest possible courses. Their widths and darkness encode no probabilities. Identify who bears each forecast error before choosing the action.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 28: Calibrate a Demand Interval

Freeze the predictor. Score 99 reserved stores with absolute errors.

$$
k=\lceil(99+1)\times0.90\rceil=90,\qquad C(x)=[\widehat f(x)-S_{(90)},\widehat f(x)+S_{(90)}]
$$

Exchangeable calibration and new scores give at least 90% marginal coverage.

The fitted predictor and score are chosen using training data alone. The coverage probability averages over the calibration sample and a new observation, conditional on training. It does not guarantee 90% coverage within every customer group or after a demand shift. With eight calibration cases the required ninth rank gives an infinite threshold. Prediction intervals concern future outcomes; confidence intervals for mean demand concern a population quantity.

Source: M7 §7.24. ../03_Data_and_Code/Conformal_Prediction/README.md

## Slide 29: Aggregate Coverage Can Hide Segment Errors

Same 100 synthetic stores. Mean width: 20.0 pooled; 20.8 within segment.

**Figure description:** Pooled intervals cover 90 of 100 stores: 80 of 80 regular and 10 of 20 volatile stores. Separate calibration covers 98 overall: 80 regular and 18 volatile. The common axis runs from zero to one hundred percent and a dashed line marks the ninety-percent target.

[Editable TikZ](../06_Lecture_Notes/figures/M07_conformal_groups.tex)

Calibration uses 80 regular and 19 volatile stores distinct from evaluation. The pooled threshold is ten demand units. Separate predefined-group thresholds are eight and twenty, producing widths of sixteen and forty. Their weighted mean is 20.8. These are constructed records and an imposed predictor. Within-group guarantees require exchangeability within groups and sufficient calibration data; statistical coverage alone does not establish customer benefit.

Source: M7 §7.24.2. ../03_Data_and_Code/Conformal_Prediction/demand_intervals.py

## Slide 30: A Complaint Can Have Several Plausible Labels

Synthetic probabilities; 19 labeled calibration cases; three unlabeled queries.

**Figure description:** At probability threshold 0.35, the three queries yield billing alone, billing plus delivery, and an empty set. Multiple-label and empty sets go to human review. The singleton is a routing candidate.

[Editable TikZ](../06_Lecture_Notes/figures/M07_conformal_sets.tex)

The eighteenth ordered true-class score is 0.65. Include a label when one minus its probability is at most 0.65. The queries have no observed labels, so the example reports no test accuracy. Marginal set coverage does not control error conditional on singleton routing. Evaluate referral error, queue size, waiting time, and customer consequences separately. An empty set is a reason to seek information; it is not proof of distribution change.

Source: M7 §7.25. ../03_Data_and_Code/Conformal_Prediction/complaint_sets.py

## Slide 31: Reconstruction and Customer Review

Synthetic customer records: compare preserving dominant stylistic variation with retaining a signal for review.

A preserves dominant variation while losing the signal required for review.

**Figure description:** Four invented vectors have style coordinates of plus or minus 100 and review coordinates of plus or minus 1. A has 0.010% total FVU and 0 of 2 review recall; B has 0.040% FVU and 2 of 2 recall. Rescaling style to 1 reverses the FVU ranking without changing routing.

[Editable TikZ](../06_Lecture_Notes/figures/M07_reconstruction_routing.tex)

The four equally weighted cases are synthetic; no model was trained. A keeps style and sets review to zero. B multiplies style by 0.98 and preserves review. The rule sends cases for review when the reconstructed second coordinate is positive. Accuracy over all four cases is 50% and 100%, while recall uses the two positive cases. Both comparisons use identical records.

Source: M7 §§7.39–7.40. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 32: Aggregate Error Weights the Components

At fixed coordinate units and a common evaluation population:

$$
\operatorname{FVU}=\sum_j w_j\operatorname{FVU}_j,\qquad w_j=\frac{V_j}{\sum_k V_k}
$$

Component variation sets the weights. Decision importance requires separate evaluation.

V_j is the sum of squared deviations from the coordinate mean. Each component FVU divides its reconstruction error by positive V_j. The identity uses orthogonal coordinates and the same population. Delisle and Tan study a dominant activation direction in sparse autoencoders. Their bypass retains the projection in the final reconstruction; this is not evidence that deleting the first customer-data component improves a marketing decision.

Source: M7 §§7.39–7.40. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md Nathan Delisle and Chenhao Tan, Massive Activations Confound Sparse Autoencoders, v1. https://arxiv.org/abs/2611.13548v1

## Slide 33: Exact Reconstruction, Different Features

Model interpretation: two dictionaries reconstruct the same synthetic response using different features.

The selected dictionary determines the contribution removed.

**Figure description:** Contributions (1,1) and (1,-1), or (1,2) and (1,-2), both sum to (2,0). Dashed arrows translate the second contribution. Removing the first leaves squared error 2 or 5. Positive coefficients multiply unit vectors; the coefficient penalties differ.

[Editable TikZ](../06_Lecture_Notes/figures/M07_nonunique_features.tex)

Set the two slopes to one and two. The positive coefficient sums are two times square root of 2 and two times square root of 5, so equal reconstruction can coexist with different full sparse-autoencoder losses. Removing a contribution measures its role within the chosen dictionary; a psychological interpretation requires evidence connecting it to customer behavior. Compare matched features across repeated fits, evaluate retained information on the intended task, and check the proposed meaning against independent records. Feature order and sign conventions require explicit matching. Keep causal claims and permission evidence separate.

Source: M7 §§7.39–7.40. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 34: Measured Steps and Assumed Acceptance

Synthetic sensitivity: 20 steps per second and three draft tokens.

$$
Q(a)=20(1+3a),\qquad Q(0.50)=50,\quad Q(0.75)=65
$$

Estimated tokens per second depend on the assumed acceptance fraction.

The published DeepInfer decode curves use an assumed 75% acceptance fraction. Their fixed-draft plotting convention multiplies measured steps by one plus draft length times that fraction. Here the step rate is an imposed input held fixed to isolate the accounting effect. A real change in acceptance can change runtime too. Record hardware, concurrency, context, cache reuse, and timing boundaries. Measure actual emitted tokens and elapsed time on the service workload, then evaluate correct resolution. The rate is per sequence, with no device normalization in this synthetic example.

Source: M7 §7.31.4. DeepSeek-AI (2026), sweep instructions and plotting implementation. https://github.com/deepseek-ai/DeepInfer/blob/68f0edbe7f273b2465303b014a5b763b0d3643df/examples/README.md ../03_Data_and_Code/Inference_Efficiency/evaluation_protocol.py

## Slide 35: Distances Survive a Change of Coordinates

A fixed classifier refers to a particular coordinate system.

**Figure description:** Eight invented cases have style coordinates minus three, minus one, one, and three, each paired with review values minus one and one. A ninety-degree rotation preserves distances. The positive-second-coordinate classifier changes from eight to four correct decisions. Circle markers denote review-required cases; squares denote the other cases.

[Editable TikZ](../06_Lecture_Notes/figures/M07_alignment_coordinates.tex)

Before rotation the second coordinate is the imposed review label. After rotation it is the original style coordinate. Half of the positive-style cases require review. Shading indicates the positive second coordinate in each panel. The comparison fixes cases, labels, and classifier while changing coordinates. Distances are identical; the classification change is a compatibility failure.

Source: M7 §§7.42–7.43. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 36: Geometry and Classification Rank Differently

The evaluation target determines which representation ranks higher.

**Figure description:** Three pairs of bars show neighbor overlap and accuracy on eight synthetic cases. An unmapped rotation gives 100% and 50%; compressed style gives 50% and 100%; fitted alignment gives 100% and 100%. Neighbor overlap uses two neighbors per case.

[Editable TikZ](../06_Lecture_Notes/figures/M07_alignment_scores.tex)

The style compression multiplies the first coordinate by 0.2 and leaves the second unchanged. A training-fitted map uses style values minus four, minus two, two, and four, paired with both review values. These training points differ from the test points. Orthogonal transformations and positive scaling preserve Euclidean neighbor order. Pairing matters when estimating the map, and a fixed classifier can be sensitive to coordinate orientation.

Source: M7 §§7.42–7.43. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 37: Alignment and Retraining on mHealth

| Configuration | Correct / 1,500 | Neighbors |
| --- | --- | --- |
| Word reference | 522 | 100% |
| Character, original classifier | 119 | 22% |
| Aligned character | 430 | 22% |
| Character, retrained classifier | 531 | 22% |

32 dimensions chosen on validation; ten-neighbor overlap with word features.

The four accuracies are 34.80%, 7.93%, 28.67%, and 35.40%. All comparisons use the same 1,500 equally weighted unseen descriptions. Vocabulary, IDF, SVD, maps, and ridge classifiers use training data. The dimension is chosen from 8, 16, and 32 using aligned validation accuracy. Ten test descriptions have categories absent from training and remain errors. All three character geometries have identical neighbors. The nine-case difference between compatible classifiers is descriptive for this sample. Full code and per-category results are optional practice.

Source: M7 §§7.42–7.43. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 38: Prediction and Outcome Coverage

McBroken forecasts use later dates and observed-label denominators.

**Figure description:** The figure compares forecast performance while preserving the distinction between known labels and missing future outcomes.

[Editable TikZ](../06_Lecture_Notes/figures/M07_mcbroken_prediction.tex)

The course example checks information availability at the forecast origin and uses chronological evaluation. Missing outcome counts remain alongside accuracy measures.

Source: M7, Section 7.18.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md

## Slide 39: Three Alerts, Different Decisions

| Event | Observation | Next Check |
| --- | --- | --- |
| Payment Fault | Lower Completion | Service Records |
| Campaign | More Visits | Campaign Records |
| Collection Failure | Lower Coverage | Collection Logs |

Three synthetic stores; one twenty-minute event of each type.

Training has 2,160 store-minutes, validation has 1,080 normal store-minutes, and evaluation has 1,080 later store-minutes. Six whole evaluation runs remain nominal. The event label includes the successful campaign. An alert identifies unusualness under the fitted reference; a response requires interpretation and supporting evidence. The twenty-minute case occupies minutes 125–145 of the application block. The payment fault reduces completion and raises support contacts after a five-minute delay. The campaign raises visits and payments under the same payment-success mechanism. The collection failure reduces recorded counts and coverage. Review campaign capacity and collection-system records before selecting a response.

Source: M7 §§7.29–7.30. ../03_Data_and_Code/Anomaly_Diagnosis/README.md

## Slide 40: A Strong Symptom Can Follow the Cause

Synthetic payment event: support contacts rank first by mean standardized deviation.

**Figure description:** The imposed service interruption directly changes latency and completion and produces support contacts with a five-minute lag. Support persists after recovery; its average deviation in the true window is 30.45.

[Editable TikZ](../06_Lecture_Notes/figures/M07_anomaly_mechanism.tex)

The data generator specifies the cause, while the diagnostic score ranks deviations in observed variables. Mean standardized support deviation is 30.4533 within the true interval and 32.5105 within the matched alert interval, showing that a stronger symptom can appear after the initiating event. These descriptive rankings need payment traces or other mechanism evidence to justify a repair decision. M7 §7.29.2 defines the score scales and floors.

Source: M7 §§7.29–7.30. ../03_Data_and_Code/Anomaly_Diagnosis/README.md

## Slide 41: Any Overlap Can Reward a Broad Prediction

Same true event [40,60); interval endpoints are exclusive.

**Figure description:** Precise [40,60), delayed [45,65), and full-window [0,120) predictions all overlap. Their intersection-over-union values are 1.00, 0.60, and one-sixth.

[Editable TikZ](../06_Lecture_Notes/figures/M07_anomaly_intervals.tex)

The delayed prediction intersects fifteen true minutes and spans a twenty-five-minute union. Absolute onset errors are zero, five, and forty minutes. The actual synthetic payment alert interval is [40,65), whose IoU is 20/25=0.80 because support contacts persist. Missed events and multiple-event matching require explicit conventions; the program permits one event per run.

Source: M7 §§7.29–7.30. ../03_Data_and_Code/Anomaly_Diagnosis/README.md

## Slide 42: A Changed Record Needs a Matched Comparison

Virtual-customer tests: edit a fictional record’s ownership, memory, ability, or goal and compare responses.

Matched fictional records test model dependence. Population validity needs human evidence.

**Figure description:** A record intervention branches into action choices, matched and unrelated controls, and a separately elicited report. The final interpretation preserves coverage and answer-order checks.

[Editable TikZ](../06_Lecture_Notes/figures/M07_twin_interventions.tex)

The four component tests change ownership, a store memory, software ability, or a subscription goal. Each uses eight counterbalanced presentations. Choices and reports are separate model calls. A change can show dependence on the supplied record while leaving generic instruction following and human validity unresolved. Paired human outcomes can correct a specified prediction mean under representative sampling and independent inference data (Angelopoulos et al., 2023). Correcting the population mean leaves generated individual answers and follow-up questions requiring separate evaluation (Krsteski et al., 2026). M7 Sections 7.37.4–7.37.5 price an independent correction pilot. With weak correlation its uncertainty can erase the gain, and selective human observation can retain bias.

Source: (Yoshizawa and Kanai, 2026). Original course experiment: [Virtual Twins](../03_Data_and_Code/Virtual_Twins/README.md). [M7 §§7.36.3–7.36.5](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md). [Calibration and assumptions](../01_Resources/31_Auxiliary_Data_and_Bias_Geometry/CALIBRATION_AND_ASSUMPTIONS.md).

## Slide 43: Stable Answers Can Ignore Relevant Information

Virtual-customer tests: copy or delete fictional histories, then check whether the model uses the changed record.

Recorded model outputs on fiction: stability and control accuracy answer different questions.

**Figure description:** Three model sizes are compared on agreement after copying, rewriting, and removing history, alongside arithmetic-control accuracy. Each agreement pools 24 matched behavior probes; arithmetic uses 168 prompts.

[Editable TikZ](../06_Lecture_Notes/figures/M07_twin_stability.tex)

A constant answer rule can preserve every response across copies and deleted histories. Answer-order counterbalancing exposes whether the semantic choice changes when the same label refers to a different action. The output tables retain free-generation format failures and the separate forced-choice experiment. These finite computations estimate no consumer-population quantity. Causal benchmarks raise a related question about information use. CLadder supplies graphs and probability information (Jin et al., 2023). A subsequent analysis reports shortcut predictors and limited sensitivity to some information ablations (Clarke et al., 2026). These are separate published findings; the fictional-history figure does not reproduce those experiments. Compare matched questions where causal inputs change the correct answer, and irrelevant edits where it remains fixed. Retained surface features can predict labels, so chance accuracy after deletion need not be the right baseline. Shortcut availability alone does not prove a particular model used it. M7 §7.52.

Source: (Yoshizawa and Kanai, 2026). Original course experiment: [Virtual Twins](../03_Data_and_Code/Virtual_Twins/README.md). [M7 §§7.36.3–7.36.5](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md). [Causal benchmark readings](../01_Resources/55_Identification_and_Consumer_Protection/CAUSAL_DESCRIPTION_GAP.md).

## Slide 44: Nike: Forecasts and a Changed Marketplace

Nike acquired Zodiac in 2018 to support its direct strategy; later disclosures reassessed channel balance.

A channel decision can change the conditions behind a forecast.

**Figure description:** Retail access, brand investment, and promotions contribute to recorded purchases. Records inform a customer forecast and a proposed channel shift. The shift can change reach, discovery, and incentives, affecting future purchases. Conceptual relationships to investigate, not estimated effects or a diagram of Zodiac software.

[Editable TikZ](../06_Lecture_Notes/figures/M07_nike_channel_scope.tex)

Nike acquired Zodiac in 2018 as part of its direct strategy. The acquired business used transaction histories to estimate customer lifetime value (Nike, 2018; The Wharton School, 2019). A useful customer forecast leaves a further question about demand under a changed distribution arrangement. The chicken analogy concerns the inference from a recurring pattern to the conditions that sustain it. Nike adds the possibility that the decision itself changes those conditions. Numerical convergence does not settle that premise. A pilot should compare outcomes across channels, including purchases lost through changes in discovery or service. The public disclosures establish a strategic reversal without identifying the causal contribution of Zodiac.

Source: [Nike source record](../01_Resources/58_Abstraction_Institutions_and_Explanation/NIKE_AND_PREDICTIVE_SCOPE.md); M7 §7.1.2 and M9 §9.67.7.

## Slide 45: Evaluate a Customer-Service Assistant

| Outcome per 12 Attempts | A | B |
| --- | --- | --- |
| Valid Format | 11 | 12 |
| Correct Eligibility | 9 | 11 |
| Correct Resolution | 8 | 7 |

Synthetic: four tasks, three responses per task, and fixed saved outputs.

A retailer needs correct eligibility decisions, refund amounts, and completed actions. All 24 responses and action receipts are authored. B ranks higher on eligibility, while A ranks higher on resolution. A has one timeout. B has schema-valid wrong amounts and incomplete actions. Both configurations have at least one correct eligibility response on each task, but choosing that response would require further information. Twelve responses still cover four distinct tasks. Preserve task grouping, exact attempt keys, raw outputs, and the rubric version. The DeepInfer protocol similarly distinguishes repeated samples from distinct questions and separates generation from scoring. Ask which outcome answers the service decision, which error consumes review capacity, and what fresh cases could change the recommendation.

Source: M7 §§7.32.3–7.32.5. ../03_Data_and_Code/Inference_Efficiency/evaluation_protocol.py ../07_Labs/Inference_Efficiency/EVALUATION_PROTOCOL.md DeepSeek-AI (2026). https://github.com/deepseek-ai/DeepInfer/blob/68f0edbe7f273b2465303b014a5b763b0d3643df/eval/README.md
