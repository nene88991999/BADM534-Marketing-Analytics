# Constructing the Cost of Rigor

By Nathan Yang

## Decision

A consumer-protection office has credible grounds for concern and an unresolved causal magnitude. It must choose whether to seek records, introduce a reversible safeguard, or wait for stronger evidence. Assess the rule that governs this decision and develop a concept that makes its consequences for affected people clear.

Use this exercise as an alternative within the 25-minute Session 14 midpoint activity. It is ungraded practice. Full methodological detail and Python remain in the linked notes and example folders.

## Starting Definition

The **cost of rigor** is the burden imposed on affected people when satisfying a specified evidentiary requirement delays, restricts, or prevents a response, relative to a feasible alternative. Revise this definition if your comparison reveals an ambiguity or an omitted distinction. Conceptual engineering allows a proposal to be evaluated through its purpose, application conditions, and consequences (Thomasson, 2021; n.d., lecture 2).

## Choose a Comparison

| Case | Evidence Supplied | Question for the Proposed Concept |
| --- | --- | --- |
| [Hierarchical pooling](../../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/README.md) | A released-data reanalysis and a separate synthetic consumer-harm calculation; the [method crosswalk](../../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/METHOD_CROSSWALK.md) locates the conditional regression update. | Under the synthetic fixed posterior rule, whose accuracy improves and whose harm becomes harder to flag? |
| [Causal comparisons](../../03_Data_and_Code/Identification_and_Protection/README.md) | Synthetic staggered adoption with explicit targets, weights, variances, and detection probabilities. | Does the proposed requirement change information, the estimand, or the action threshold? |
| [Electricity reassurance](../../01_Resources/41_Statistical_Claims_and_Decisions/PUBLIC_COMMUNICATION_AND_PUBLICATION.md) | Reported estimates, inverse-power calculations, and the public claim under scrutiny. | What grounds justify investigation while the evidence remains insufficient for categorical reassurance? |

An inquiry, a safeguard, an accusation, and a sanction need separate justifications. Specify one action. Compare alternatives available at the same decision date and over the same horizon. Keep the actual estimates separate from hypothetical institutional rules and synthetic harms.

## Discussion Sequence

| Minutes | Task | Written Result |
| --- | --- | --- |
| 0–3 | Select the requirement, action, and affected person. | A precise decision statement. |
| 3–8 | Define the proposed concept and distinguish related concepts. | One definition, one application, and one counterexample. |
| 8–15 | Compare feasible rules using the supplied evidence. | A burden comparison with its evidentiary status. |
| 15–21 | Develop the strongest objection and test the factual premise. | A finding or argument that would change the conclusion. |
| 21–25 | Revise the concept and defend an ought conclusion. | A connected argument and a review condition. |

## Comparison Record

- **Purpose:** Which neglected relationship should the concept make intelligible?
- **Requirement:** Which statistical property or evidentiary threshold is invoked, and by whom?
- **Action:** What response is delayed, restricted, or withheld?
- **Alternative:** What could the decision maker feasibly do with the same available information?
- **Personal burdens:** Who bears exposure, waiting, mistaken restriction, loss of service, or the cost of obtaining evidence?
- **Support:** Which statements are observed, calculated under synthetic assumptions, or proposed as normative premises?
- **Counterexample:** When would the requirement prevent a serious mistake without creating the claimed additional burden?
- **Revision:** Which evidence or reason would defeat the allegation or change the definition?

## Worked Interpretation

In the pooling construction, a fixed credibility rule uses a conditional posterior to decide which groups receive protection. Stronger pooling toward a low mean can reduce average error while leaving a substantially harmed minority less likely to receive protection. The concept directs attention to the relationship between estimation and the institutional rule. Compare missed harms with false flags and the burdens of the proposed response. The numerical consumer losses belong to the synthetic construction; the retail reanalysis establishes no consumer injury or unlawful conduct.

In the causal example, identify the target before comparing power. A restriction can sacrifice useful information when its additional flexibility is unnecessary under the specified population. A different effect pattern can make that flexibility essential to estimating the intended target. A proposal that labels every identifying restriction harmful fails this comparison. Preserve both cases when evaluating the concept.

The electricity case supplies a different application. Weak detection leaves relevant harms unresolved, while public reassurance can give that uncertainty an unsupported meaning. Assess a feasible records request or review separately from a claim that an actual household loss has been causally established.

## Reasons and Evidence

Inductive risk concerns the consequences of uncertain inference. Opportunity cost concerns the value of a foregone alternative. Decision-theoretic loss evaluates outcomes under a specified criterion. The proposed cost of rigor focuses attention on how making an evidentiary requirement a condition for action distributes burdens among people. Its usefulness depends on whether that emphasis clarifies the decision beyond these established concepts.

A Scanlonian conclusion answers the strongest individual objections to competing principles. A monetary sum can describe some consequences; reasonable rejection also concerns severity, dependence, authority, and feasible alternatives. State why the selected person ought to bear the burden, or why the rule ought to change. Disagreement with the instructor is compatible with a successful argument when the premises and comparisons withstand scrutiny.

## Replication and Sources

The [pooling README](../../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/README.md) provides commands, environment requirements, source provenance, and checks. Complete matching Python appears in [M4 §4.31](../../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md#431-released-retail-data-integrated-heterogeneity-and-competing-explanations) and [M6 §6.46](../../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md#646-greater-precision-and-fewer-detected-harms). The [causal-comparison README](../../03_Data_and_Code/Identification_and_Protection/README.md) provides its standard-library commands and independent checks; complete Python appears in M6 §6.53. Use the maintained programs and their full outputs.

[Conceptual-engineering readings](../../01_Resources/58_Abstraction_Institutions_and_Explanation/CONCEPTUAL_ENGINEERING.md) distinguish source arguments from their course applications. [M9 §§9.56.2–9.56.4](../../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md#9562-creating-concepts-for-a-consequential-decision) develops the definition and its philosophical assessment.
