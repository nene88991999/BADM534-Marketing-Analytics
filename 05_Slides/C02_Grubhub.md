# Grubhub: Fees, Exit, and Consumer Agency

By Nathan Yang

Grubhub case. M1–M9. 170 minutes. Alternative class sequence; no additional scheduled meeting.

[PDF](C02_Grubhub.pdf) | [LaTeX](C02_Grubhub.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Reproduce observed price comparisons while preserving missing information.
- Distinguish historical evidence, causal questions, prediction, and synthetic decisions.
- Defend a policy through explicit premises, personal objections, and feasible alternatives.

## Related Materials

- [Detailed notes](../06_Lecture_Notes/cases/Grubhub.md)
- [Notes PDF](../06_Lecture_Notes/Grubhub_Case.pdf)
- [Data and complete Python](../03_Data_and_Code/Grubhub/README.md)

[Midpoint activity: Fees, Exit, and a Reasonable Objection](../07_Labs/Grubhub/README.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–35 | 1–10 | Decision, legal record, and current sampling |
| 35–75 | 11–21 | Prices, clusters, text, and institutional evidence |
| 75–100 | 22–26 | Group activity and cross-examination |
| 100–110 | 26–26 | Break |
| 110–145 | 27–35 | Experiments, prediction, choice, and retention |
| 145–170 | 36–45 | Adaptive objectives, moral judgment, and policy |

## Slide 1: Grubhub: Fees, Exit, and Consumer Agency

Marketing Analytics. By Nathan Yang.

## Slide 2: Know the Total Before Choosing

Customers need the full price before they commit.

![A takeaway meal rests on a folded receipt that conceals part of a small collection of coins.](assets/meal_total_cost.png)

**Image description:** A takeaway meal rests on a folded receipt that conceals part of a small collection of coins.

Separate the advertised price, early disclosures, cart total, and final payment. The historical case and current observations supply distinct evidence about when customers can see the relevant costs.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: The Platform’s Decision

- When should mandatory charges appear?
- How easily should a subscriber leave?
- What counts as a successful transaction?

A conversion measure records whether an order is completed. The justification for increasing conversion depends on the information and opportunities available to the person completing it.

## Slide 4: Three Records, Three Questions

Historical allegations, legal requirements, and a current snapshot.

**Figure description:** Three columns distinguish the complaint, entered order, and current observations.

[Editable TikZ](../06_Lecture_Notes/figures/M09_grubhub_evidence.tex)

The complaint is a selected adversarial record. The entered order imposes obligations without admission of the allegations. The current sample supplies observed interface facts at one address and time.

## Slide 5: The Historical Record

- Complaint filed December 17, 2024.
- Order entered December 31, 2024.
- Allegations resolved without admission.

The defendants neither admitted nor denied the allegations apart from jurisdictional facts. The case can scrutinize the described mechanism while preserving that procedural status. Sources: (FTC and Illinois, 2024; U.S. District Court, 2024, finding 4).

## Slide 6: What Was Advertised?

One example reproduced in the complaint.

**Figure description:** The diagram adds USD 2.49 advertised delivery and USD 5.00 additional fees to reach USD 7.49 mandatory fees.

[Editable TikZ](../06_Lecture_Notes/figures/M09_grubhub_fees.tex)

Figure 5 and paragraph 47 support the amounts. The screenshot capture date is unknown. Its appearance in a complaint supplies no representative frequency of affected transactions. Source: (FTC and Illinois, 2024).

## Slide 7: A Payment and a Burden

- Full payment includes food, service, tax, and tip.
- An unexpected charge can alter a decision.
- Welfare requires a relevant alternative.

The USD 16.57 total is not a harm estimate. A customer may value food and delivery. Ask whether complete information would change the order, restaurant choice, or decision to purchase, and whether the delayed information wastes time.

## Slide 8: Search Effort Changes the Decision

- Choose a restaurant.
- Construct an order.
- Discover a mandatory charge.

A customer who reaches a late fee has already spent effort. Restarting can be costly even when the final payment button can be declined. The complaint reports a fee presentation test with unchanged total fees, but does not release the microdata or effect uncertainty. Source: (FTC and Illinois, 2024, paragraphs 50–56).

## Slide 9: Current Evidence Changes the Premise

- Delivery charges appeared on available menus.
- Service percentages appeared beside them.
- A displayed threshold offered a fee waiver.

These are November 29, 2026 observations at the public Chicago reference address. They qualify an assertion that the historical disclosure allegation describes the current sampled menus. They do not establish every checkout condition.

## Slide 10: The Current Sampling Frame

| Record | Count |
| --- | --- |
| Selected menus | 30 |
| Fees displayed | 29 |
| Closed restaurant | 1 |
| Separate pilot bags | 3 |

One address, one collection date, logged-out nonmember.

The first 30 All Stores listings define a platform-ranked convenience sample. The three bags come from a separate restaurant. They are neither repeated waves nor 90 checkout observations.

## Slide 11: Missing is Different from Zero

- Retain the closed restaurant.
- State the 29-menu fee denominator.
- Leave final checkout fields unavailable.

Final checkout required an account in the pilot. Taxes, tips, and final checkout totals remain missing. Filling these values with zero would fabricate an observation; dropping the closure silently would obscure the sampling process.

## Slide 12: Three Observed Bags

| Quantity | Food | Fees | Food + Fees |
| --- | --- | --- | --- |
| 1 | 10.49 | 4.48 | 14.97 |
| 4 | 41.96 | 8.70 | 50.66 |
| 5 | 52.45 | 0.00 | 52.45 |

USD before tax and tip; one item, one pilot restaurant.

The item costs USD 10.49. Charged fees at five units were zero. Crossed-out comparison amounts are stored separately and are not added to the charged total.

## Slide 13: Crossing the Threshold

An extra item adds USD 1.79 before tax and tip.

**Figure description:** Separate point series show food subtotals and food plus charged fees at one, four, and five units.

[Editable TikZ](../06_Lecture_Notes/figures/M09_grubhub_bags.tex)

Four to five items adds USD 10.49 in food and reduces fees by USD 8.70. A customer who already values the extra food may benefit. The observation contains no actual customer choice or valuation.

## Slide 14: The Incremental Decision

Calculate the extra payment before tax and tip.

$$
\Delta P=\Delta B-\Delta F=10.49-8.70=1.79
$$

Additional food spending less the fee reduction, in USD.

B is food subtotal and F is the reduction in charged fees. The comparison excludes tax and tip. The consumer should compare the incremental cost with the value of the additional food and its other consequences.

## Slide 15: Check the Posted Rule

- One small bag displayed a USD 2.49 service fee.
- Sixteen percent of its subtotal is about USD 1.68.
- Preserve the observation and investigate the rule.

The minimum-fee rule was not established. Above the waiver threshold, the crossed-out service amount also differed from the menu cap, while the charged amount was zero. A cleaning rule should not force distinct interface fields to agree.

## Slide 16: A Descriptive Regression

- Outcome: posted delivery fee in USD.
- Regressor: posted service percentage.
- Slope: −0.186 USD per percentage point.

The regression uses 29 available selected menus. It summarizes fee packaging within that sample. Restaurant contracts and delivery conditions may determine both variables, so changing a rate is a separate causal question.

## Slide 17: Group the Fee Profiles

Three clusters; 29 available menus.

**Figure description:** The scatterplot groups standardized delivery fees and service percentages. Identical profiles overlap.

[Editable TikZ](../06_Lecture_Notes/figures/M09_grubhub_clusters.tex)

The clusters contain 3, 15, and 11 menus. These are fee profiles, not customer segments or classifications of harm. The cap is excluded because it is proportional to the percentage in this snapshot.

## Slide 18: A Cluster Needs a Purpose

- Standardize comparable analytical dimensions.
- Inspect two, three, and four clusters.
- Ask whether the grouping informs collection or choice.

The source program reports silhouette values for each cluster count. Small selected samples and repeated fee profiles can produce clean-looking partitions with little behavioral meaning. The interpretation should remain at the menu level.

## Slide 19: Retrieve, Then Read

- Fourteen selected complaint paragraphs.
- Compare fee and cancellation queries.
- Assess clusters against explicit teaching codes.

TF–IDF helps locate candidate passages. The selected paragraphs have single-coder teaching labels. Read the full paragraph and its page context before using it as evidence. Corpus frequencies do not measure transaction prevalence.

## Slide 20: Who Produced the Record?

- The platform records transactions.
- Plaintiffs select allegations and examples.
- The analyst defines outcomes and exclusions.

Data are shaped by institutional purposes. An internally consistent table can omit attempted cancellation, confusion, or lost search time. Identify which experience the recording process makes visible and what additional evidence would address a consequential gap.

## Slide 21: Whose Reasons Count?

One order affects customers, restaurants, and couriers.

![A household bowl, a restaurant wok, and a delivery bag with bicycle wheel are connected by one pale ribbon.](assets/delivery_burdens.png)

**Image description:** A household bowl, a restaurant wok, and a delivery bag with bicycle wheel are connected by one pale ribbon.

A budget-constrained customer, a restaurant owner, and a delivery worker may object for different reasons. Specify the personal burden, the feasible alternative, and whose consent or remedy addresses it.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 22: Activity: Recommend a Policy

- Compare early disclosure, delayed disclosure, and a fee waiver.
- Name the strongest individual burden.
- Reach a conclusion using “ought.”

Minutes 75–80: read the public worksheet and make an individual judgment. Use the historical fee example and current bag observations. The exercise is ungraded. Worksheet: [Fees, Exit, and a Reasonable Objection](../07_Labs/Grubhub/README.md).

## Slide 23: Separate the Premises

- What was observed?
- What is alleged or assumed?
- Which principle supports the proposed action?

Minutes 80–85: compare individual premises in the group. An observed fee supports a payment calculation. A mechanism involving confusion requires additional evidence. A normative premise explains why a particular burden matters.

## Slide 24: Compare Feasible Alternatives

- Recover delivery costs transparently.
- Keep the option to decline an offer.
- Honor a request to stop recurring charges.

Minutes 85–90: compare the consumer’s objection with the personal interests of workers and restaurant owners. Ask whether early disclosure and easy exit address the conflict while preserving a valuable service.

## Slide 25: Cross-Examine the Argument

- Which fact would change the judgment?
- Does conversion establish benefit?
- Does a positive fee establish harm?

Minutes 90–95: exchange arguments with another group. Require a concrete answer about information, behavior, and the relevant alternative. Include the current evidence favorable to the platform.

## Slide 26: State the Reasoned Decision

- Empirical premise and strongest objection.
- Strongest reply and feasible policy.
- Revised conclusion; then a ten-minute break.

Minutes 95–100: report the revised recommendation. Break from minute 100 to 110. No additional activity or grading requirement is implied.

## Slide 27: An Experiment on Disclosure

- Hold the final price and available food fixed.
- Randomize when mandatory charges appear.
- Measure every assigned participant.

An independent prototype can compare information timing without manipulating real platform customers. Prespecify informed-choice and commercial outcomes. Any actual human-participant study requires an appropriate protocol and institutional review.

## Slide 28: Selecting Purchasers Changes the Comparison

Completion is a post-assignment outcome.

**Figure description:** Randomized disclosure and prior needs both affect completion; both can also affect understanding.

[Editable TikZ](../06_Lecture_Notes/figures/M09_grubhub_selection.tex)

Conditioning on completed orders can associate random assignment with budget or urgency. The main intention-to-treat comparison includes participants who decline to buy.

## Slide 29: The Synthetic Trial

- 1,600 generated participants.
- Balanced assignment within urgency strata.
- Completion and understanding for everyone.

Budget and urgency are generated before treatment. The response probabilities are specified teaching assumptions. No generated participant or treatment effect is a Grubhub customer observation.

## Slide 30: Two Outcomes, Different Implications

Synthetic effects with 95% normal intervals.

**Figure description:** The completion interval crosses zero, while the understanding interval is negative.

[Editable TikZ](../06_Lecture_Notes/figures/M09_grubhub_experiment.tex)

Completion changes by 2.90 percentage points, with interval −1.86 to 7.66. Understanding changes by −15.31 points, with interval −19.48 to −11.15. Preserve both outcomes; neither is an estimate of the company’s treatment effect.

## Slide 31: Plan for a Meaningful Difference

- Specify five percentage points before collecting data.
- Use a conservative binary-outcome variance.
- About 1,570 participants per arm for 80% power.

This normal approximation uses a two-sided 5% test and baseline 0.5. It excludes attrition and multiplicity allowances. The 1,600-person simulation is smaller than this planning target. An imprecise result cannot establish negligible harm.

## Slide 32: Prediction Leaves the Goal Open

- Fit preprocessing on training participants.
- Evaluate completion on held-out participants.
- Ask whether the predicted action serves the customer.

The synthetic model uses 1,120 training and 480 test records. Brier scores are 0.227 for the logistic model and 0.237 for a training-rate baseline. This improvement addresses prediction; customer understanding remains a separate outcome.

## Slide 33: Which Product Attributes Count?

- Total price and delivery time.
- Early information and easy exit.
- A credible outside option.

The conjoint-style illustration supplies coefficients and calculates conditional choice shares. A real study must make future exit burdens intelligible and distinguish stated choice from informed consent. No consumer preferences are estimated in this dataset.

## Slide 34: When Retention Includes Failed Exit

Synthetic twelve-month values per initial subscriber.

**Figure description:** Firm margin and unwanted charges both increase with the assumed probability of failed cancellation.

[Editable TikZ](../06_Lecture_Notes/figures/M09_grubhub_retention.tex)

At zero exit failure, firm margin is USD 18.57. At 20% initial failure it is USD 19.82, with USD 3.14 unwanted charges. Transition probabilities, prices, margins, and discounting are explicit model inputs.

## Slide 35: An Active Subscription Has Several Meanings

- The customer values continued service.
- The customer changed their mind about leaving.
- A request to stop was unsuccessful.

A single active-status field can combine these states. Predicting it precisely does not identify which state generated revenue. Record attempts and completed requests when assessing exit, subject to privacy and access constraints.

## Slide 36: Adaptive Allocation Follows Its Objective

| Synthetic Policy | Delayed Share | Expected Understanding |
| --- | --- | --- |
| Conversion only | 94.1% | 66.18% |
| Comprehension constraint | 0% | 85.00% |

1,000 assignments; specified response probabilities.

The conversion policy explores 10% of the time. The constrained policy admits only interfaces with assumed understanding at least 0.80. Those probabilities are known in the illustration; a real constraint would require separate measurement and uncertainty.

## Slide 37: Choose a Justifiable Objective

A policy should preserve a reasonable way to leave.

![An orange ribbon loops around pegs on its way to a takeaway box; a loose navy cord leads into open space.](assets/checkout_exit.png)

**Image description:** An orange ribbon loops around pegs on its way to a takeaway box; a loose navy cord leads into open space.

An adaptive policy optimizes the objective supplied to it. Evaluate total-price comprehension and the ability to leave alongside completion rates, and distinguish a simulated design from observed platform behavior.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 38: State the Maxim

- Defer a mandatory cost after search effort.
- Use reluctance to restart to increase conversion.
- Ask whether the practice respects the customer’s reasons.

A Kantian assessment concerns the principle governing the action and respect for persons as ends. The empirical premise about delayed information and its consequences must be established for the practice under consideration. Source: (Kant, 1785, 4:429).

## Slide 39: Build the Scanlonian Argument

Premises, personal objections, and feasible alternatives.

**Figure description:** The diagram connects empirical and normative premises to objections, replies, and a conditional judgment.

[Editable TikZ](../06_Lecture_Notes/figures/M09_grubhub_reasons.tex)

A conversion gain alone does not answer the objection of a customer facing avoidable costs of comparison or exit. Compare the strongest individual complaints under alternative principles. Source: (Scanlon, 1998, chapter 5).

## Slide 40: Take the Strongest Reply Seriously

- Delivery requires resources.
- Workers and restaurants can have substantial interests.
- Transparent charges may support a valuable service.

Trace the firm’s claimed loss to actual burdens on people. Then assess whether early disclosure or easier exit addresses the consumer’s objection while allowing cost recovery. Profit and a personal moral complaint are not interchangeable quantities.

## Slide 41: Evidence Can Revise a Critique

- Current menus disclose service percentages.
- The pilot fee waiver is real.
- Customer understanding still requires evidence.

The case retains observations favorable to the platform. A critic should revise the empirical premise when a practice changes. This requirement strengthens the argument by making its conclusion responsive to evidence.

## Slide 42: The Entered Order

- Additional mandatory-fee disclosure.
- Fee disclosure when selected items are displayed.
- Cancellation at least as easy to find and use as enrollment.

These requirements arise from the December 31, 2024 order, sections I and VI, in FTC v. Grubhub. Government charges and optional tips receive specified treatment. This sampled interface review is not a comprehensive legal-compliance determination.

## Slide 43: A Broader Policy Inquiry

- Food-delivery fee notice issued April 16, 2026.
- The agency requested evidence and comments.
- The notice itself created no final rule.

The advance notice is 91 FR 20381, RIN 3084-AB88. Keep it separate from the case-specific entered order and from general cancellation-rule litigation. Source: (FTC, 2026).

## Slide 44: Reproduce the Evidence

- Frozen observations and source hashes.
- Complete Python and independent arithmetic checks.
- Separate historical, observed, and synthetic outputs.

Run the code from the Grubhub case directory. A new live collection is a new sample. The existing release does not contain a repeated 90-basket panel, final checkout totals, or customer microdata. Links: [Data and code](../03_Data_and_Code/Grubhub/README.md); [Complete notes](../06_Lecture_Notes/cases/Grubhub.md).

## Slide 45: A Justified Recommendation

- Disclose costs when they inform comparison.
- Honor a decision to leave.
- State what evidence could change the policy.

The recommendation connects a concrete practice to personal reasons and a feasible alternative. Analytics can reveal mechanisms, quantify comparisons, and assess uncertainty. The analyst remains responsible for defending the purpose of the intervention.
