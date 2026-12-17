# Marketing Decisions, Dialectics, and AI-Assisted Coding

By Nathan Yang

Session 01. M1, M9. 170 minutes.

[PDF](S01_Marketing_Decisions_and_AI_Coding.pdf) | [LaTeX](S01_Marketing_Decisions_and_AI_Coding.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Examine a marketing claim through its premises, strongest objection, and reasons for revision.
- Specify the decision, observation unit, information, and outcome horizon.
- Implement Python and verify results through identities and counterexamples.
- Trace recommendations through sources, premises, and reasons for revision.
- Evaluate how incentives and disciplinary traditions shape objectives and whose purposes they serve.

## Related Materials

- [M1. Marketing Decisions, Data, and AI-Assisted Python](../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md)
- [Marketing Dialectics: Foundations](../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md#91-when-a-commercial-result-becomes-a-claim-about-customers)
- [Synthetic Lecture Examples](../03_Data_and_Code/Lecture_Examples/README.md)
- [Food-Log Variables](../03_Data_and_Code/mHealth/DATA_DICTIONARY.md)
- [AI Workflow Evaluation](../03_Data_and_Code/Agent_Workflows/README.md)
- [Evidence, Claims, and Decisions](../03_Data_and_Code/Evidence_Governance/README.md)
- [Methodological Form and Documentary Evidence](../01_Resources/55_Identification_and_Consumer_Protection/METHODOLOGICAL_FORM_AND_EVIDENCE.md)
- [Presentation, Records, and a Decision](../07_Labs/Philosophical_Arguments/FORM_AND_EVIDENCE.md)
- [AI Decision Rights: Sources and Scope](../01_Resources/35_Agent_Workflow_Evaluation/DECISION_RIGHTS.md)
- [Who May Act in a Retention Campaign?](../07_Labs/Agent_Workflows/DECISION_RIGHTS.md)
- [Intelligence, System Control, and Justified Objectives](../01_Resources/35_Agent_Workflow_Evaluation/INTELLIGENCE_AS_A_RESOURCE.md)
- [Metrics, Consumer Choice, and Analytical Tools](../01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md)

[Midpoint activity: A Revenue Total That Survives Review](activities/S01.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Renewal decision and the structure of dialectical inquiry |
| 20–55 | 8–16 | Customer reasons, evidence, and AI-assisted verification |
| 55–75 | 17–21 | Interpretation and competing explanations |
| 75–100 | 22–26 | A Revenue Total That Survives Review |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Application and substantive consequences |
| 140–170 | 37–45 | Incremental value, observation units, and a justified decision |

## Slide 1: Marketing Decisions, Dialectics, and AI-Assisted Coding

Marketing Analytics. By Nathan Yang.

## Slide 2: A Merchant Chooses a Market

A forecast is useful when it improves an available decision.

![A merchant compares routes to different markets.](assets/decision_river.png)

**Image description:** A merchant compares routes to different markets.

The usefulness of a forecast depends on which action the merchant can change. Ask whose work and welfare depend on that choice, including customers and the people carrying the goods. The merchant's elevated viewpoint represents a decision position with incomplete information.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: A Renewal Offer

- A subscription firm can contact 5,000 eligible customers.
- The decision concerns incremental contribution over the next 30 days.
- Past spending, consent, and account history are available before contact.

The contact budget constrains the action. A high predicted renewal rate can reflect customers who would renew without an offer. The target must include the additional contribution caused by contact.

Source: M1, Section 1.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 4: Analytical Questions

- Description: how often do customers renew?
- Prediction: who is likely to renew?
- Causal effect: how does an offer change renewal?
- Decision: which contacts generate positive incremental contribution?

The same customer records can support different analytical objects. Predictive performance evaluates forecasts under the represented conditions. A targeting policy also needs the untreated comparison and relevant costs.

Source: M1, Section 1.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 5: The Decision Determines the Comparison

Forecasting, causal comparison, and justification answer different questions.

**Figure description:** Three parallel rows connect an action to its required comparison. No arrow makes predictive accuracy sufficient for ethical permission.

[Editable TikZ](figures/S01_decisions.tex)

Inventory depends on demand under the conditions expected at deployment. Targeting requires the change caused by contact. Whether a permissible purpose and procedure justify contact requires reasons beyond that change. The same account data can inform all three questions without making their conclusions interchangeable.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 6: Marketing Dialectics

A counterexample preserves the premises while challenging the inference.

**Figure description:** Five boxes connect claim definition, premises, a counterexample, assessment of the missing premise, and a revised conclusion. A dashed arrow returns to the claim.

[Editable TikZ](../06_Lecture_Notes/figures/M09_argument_revision.tex)

A marketing recommendation moves from evidence to a claim about what a firm should do. Identify the factual and normative premises connecting those steps. Develop the strongest objection and assess the reply under the same standards. Revision can support acceptance, a narrower claim, redesign, rejection, or suspended judgment. A compromise is not an automatic outcome. The course applies this critical discipline to commercial decisions while distinguishing it from the particular transcendental arguments in Kant (1781/1787). Philosophy in consumer research clarifies the concepts used to explain behavior; philosophy of consumer research examines its aims and evidential standards (Fritze et al., 2026). The review supplies a conceptual motivation for examining assumptions. It estimates neither the prevalence of harmful studies nor the effects of philosophical training.

Source: M9 §§9.1–9.4; M1 §1.20. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md; Fritze et al. (2026), §§2–4, https://doi.org/10.1002/arcp.70018 ; M9 §9.1.1.

## Slide 7: Which Ends Deserve Pursuit?

- Who selected the objective, and with what authority?
- Which people bear its burdens or lose a choice?
- Which reasons matter even when they are difficult to quantify?
- An accurate algorithm can advance an objectionable end.

Empirical analysis informs consequences and feasibility, while philosophical reasoning supplies the premises about ends, authority, and obligations. The limit of theoretical knowledge to objects of possible experience (Kant, 1781/1787) means that an empirical model does not exhaust the person represented. This limit differs from a missing variable that remains open to investigation. Practical respect has its own justification in the Groundwork (Kant, 1785), developed alongside these distinctions in M9 §9.41. Measuring profit alone does not establish a commitment to maximizing it regardless of other reasons. Locate the step at which an outcome is described as an improvement and used to recommend action. The moral-philosophy review motivates examining that inference (Lamberton et al., 2025, pp. 107–115).

Source: M1 §1.20 and M9 §9.41. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md; Lamberton et al. (2025), https://doi.org/10.1086/733201 ; M9 §9.1.1.

## Slide 8: Factual and Normative Premises

- A renewal record shows continued payment.
- A causal effect on renewal leaves informed endorsement to be established.
- A deployment decision needs reasons for the principle governing the practice.

Use the renewal decision to distinguish recorded behavior, interpretation, and a recommendation. The factual branch asks what happened and what alternatives are feasible. The normative branch asks why the proposed treatment is justified. A profitable offer can help a customer pursue an informed goal, while a profitable barrier can obstruct a settled refusal. Examine which description the evidence supports. Greater precision about billing leaves the definition of customer benefit and justification of the rule as separate questions. An experiment can estimate a specified effect; interviews and exit records can investigate why payment continued. A stronger empirical design does not make an unsupported normative premise valid.

Source: M9 §§9.1, 9.3–9.4, 9.30. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md; Fritze et al. (2026), §§2–4, https://doi.org/10.1002/arcp.70018 ; M9 §9.1.1.

## Slide 9: Arguments Across Representations

- Keep the same question, definitions, assumptions, and conclusion.
- Compare prose, equations, an editable diagram, and executable code.
- Predict a result, explain it independently, and test a counterexample.

An easier explanation remains responsible for the conditions that make its conclusion valid. Students choose a representation, return to the original argument, and explain where a changed assumption would change the result. Transfer to a new setting supplies a separate learning outcome.

Source: M1, Section 1.21, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 10: A Request and a Completed Action

- Define accounts, subscriptions, requests, and confirmations.
- Attach each record to its source and observation time.
- A request establishes an intention recorded by the service.
- Completion requires evidence of the subsequent action.

An ontology specifies classes, relationships, and inference rules. A CancellationRequest can belong to the broader ServiceRecord class. The class assignment does not establish execution of a cancellation. A data dictionary and explicit event relationships make AI-generated calculations reviewable.

Source: M1 §1.16 and M2 §2.25. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 11: Inference, Validation, and Evidence

- Inference follows from stated facts and rules.
- Validation checks supplied records against requirements.
- Missing information can remain unknown.
- Source evidence supports whether a premise is credible.

An OWL domain axiom can infer a subject type; it need not reject a missing explicit type. A timestamp requirement can instead flag missing data. A consistent model can contain false premises, and a contradiction may reveal an inappropriate axiom. The original Python case implements explicit checks, not OWL or SHACL. W3C OWL 2 Primer and SHACL supply the formal distinctions.

Source: M1 §1.16 and M2 §2.25. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md https://www.w3.org/TR/owl2-primer/ https://www.w3.org/TR/shacl/

## Slide 12: A Duplicate Lookup Doubles Sales

Synthetic join. One 40-dollar order matches two customer records.

**Figure description:** The original order has one row. A duplicate customer lookup produces two joined rows and an apparent 80-dollar total.

[Editable TikZ](../06_Lecture_Notes/figures/M01_join_multiplication.tex)

A many-to-one relationship requires unique customer keys in the lookup. Check key uniqueness before merging and reconcile sales afterward.

Source: M1, Section 1.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 13: An AI Coding Request

- Return one row per order and an exceptions table.
- Treat negative quantities as returns under the stated rule.
- Verify the 37-dollar example and reject missing order IDs.
- Explain each transformation before adding the next step.

A useful request specifies analytical behavior and acceptance criteria. The assistant can propose an implementation while the analyst remains responsible for the observation unit and sample rules.

Source: M1, Section 1.5, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 14: Code Errors and Missing Evidence

- A repeated daily total requires a correction to aggregation.
- Unrecorded food requires additional measurement or a recorded-behavior target.
- A coupon decision needs evidence about untreated outcomes.

The response to a failed analysis depends on the unresolved distinction. Ask for the smallest check that could distinguish a calculation error from missing information. A new model can improve implementation while leaving the missing-information problem unchanged. A validated category summary can also remove unnecessary prose generation when the decision only needs category totals.

Source: Marketing Analytics Lecture Notes, M1 §1.12.

## Slide 15: Four Independent Questions About AI Output

Passing one check leaves the other questions open.

**Figure description:** Four independent checks align execution, calculation, measurement, and justification with different evidence.

[Editable TikZ](figures/S01_checks.tex)

A duplicate join can execute while doubling revenue. An exact total can still use purchasers as the denominator for a claim about all accounts. Correct measurement can support an action customers reasonably reject. Each failure requires a different response. A generated refund can satisfy a JSON schema while specifying the wrong amount. A separate action receipt is needed to establish that the authorized refund occurred. M7 §7.32.4 supplies fixed responses for examining these distinctions.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 16: Statistical Choices in Generated Code

- Define the population, outcome, comparison, and assignment unit.
- Inspect the method and uncertainty calculation.
- Reconcile the report with executed output.
- Explain effect size and the supported managerial action.

Successful execution, an appropriate statistical method, accurate reporting, and a justified recommendation require separate evidence. Fisher-R1 motivates this distinction through hypothesis-testing tasks. Its benchmark agreement rate differs from a false-positive rate under a known null. The course reference calculations contain no measured AI-model performance. Preserve the initial generated analysis and test a frozen revision on fresh data.

Source: M1 §1.18. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 17: Execution, Revision, and Correct Calculations

AI-generated statistical code: compare completion and numerical correctness across published benchmark workflows.

| Workflow | Success | Loud / 100 | Silent / 100 |
| --- | --- | --- | --- |
| Chatbot | 83.69% | 11.76 | 4.54 |
| Self-Repair | 93.29% | 1.16 | 5.55 |
| Agent | 97.37% | 0.28 | 2.35 |

Published benchmark: 14,400 assigned runs per workflow; 40 tasks, six models.

The method, sample, target quantities, and inference convention are supplied before coding. A loud failure means failed execution or incomplete requested output. A silent failure returns complete output with an incorrect scored value. Self-repair permits three revisions after execution or completeness feedback. The agent also receives an independent-check instruction, so the comparison changes several workflow components together. The authors collected these model results; the course program reconstructs aggregates from their release.

Source: (Galiani et al., 2026). ../01_Resources/40_Econometric_Coding_Workflows/README.md

## Slide 18: Fewer Errors, a Different Remaining Problem

Silent failures are 2.35% of agent runs and 89.18% of its failures.

**Figure description:** The left panel reports loud and silent failures per 100 assigned runs. The right panel reports silent failures as a share of failures. Both use the authors' intervals from resampling 40 tasks.

[Editable TikZ](../06_Lecture_Notes/figures/M01_coding_failure_denominators.tex)

The agent has 338 silent failures among 14,400 assigned runs and 379 total failures. Lower total error and a larger silent share are compatible. Self-repair can turn an incomplete program into a complete but wrong one, exposing a different failure category. Inspect numerical validity after execution succeeds. See M1 §1.19 and the published aggregate reconstruction.

Source: (Galiani et al., 2026). ../01_Resources/40_Econometric_Coding_Workflows/README.md

## Slide 19: Verification with Counterexamples

- A duplicate lookup must trigger a failed key check.
- An unmatched customer must remain visible in the assessment.
- An empty input needs an explicit result.
- Order totals must reconcile with eligible product lines.

These checks test properties that can fail even when code runs. Repeating the program with the same input confirms reproducibility but does not independently establish correctness.

Source: M1, Section 1.5, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 20: Information and Development Feedback

Hold the model and task fixed; compare the four complete workflows.

**Figure description:** A two-by-two matrix crosses a structured data dictionary with independent development checks. No performance values are assigned to the cells.

[Editable TikZ](../06_Lecture_Notes/figures/M01_workflow_design.tex)

All cells receive the same core measurement request and output schema. Explicit information organizes the definitions, while independent feedback exposes development discrepancies and permits bounded correction. Common tools, permissions, and resource caps keep the comparison interpretable. The possible interaction is measured on a frozen evaluation task. This diagram specifies an experiment and contains no observed model performance.

Source: (Li et al., 2026, §§8–9). Original course applications: ../01_Resources/35_Agent_Workflow_Evaluation/README.md ../03_Data_and_Code/Agent_Workflows/README.md

## Slide 21: The Logging Denominator

- Eligibility uses January–June records within the recurring mHealth cohort.
- 358 users contribute 11,098 possible July user-days.
- 6,455 recorded days give a mean logging rate of 58.16%.
- Keep the 39 users with no July records.

The roster records earlier presence in the released file, not account enrollment. Count distinct dates from July 1 inclusive through August 1 exclusive. The input includes neighboring boundary dates. A zero is no recorded logging in the window; it is not zero consumption. Full source reconstruction and reference calculation appear in M1 §1.17.

Source: (Li et al., 2026, §§8–9). Original course applications: ../01_Resources/35_Agent_Workflow_Evaluation/README.md ../03_Data_and_Code/Agent_Workflows/README.md

## Slide 22: A Revenue Total That Survives Review

- An AI assistant joins orders to a customer lookup and reports revenue by segment. The code executes, and the overall result looks plausible.
- Would you accept the segment totals? Name the first check you would require.
- Discuss in a small group and give one reason for your initial judgment.

An AI assistant joins orders to a customer lookup and reports revenue by segment. The code executes, and the overall result looks plausible.

Source: [Midpoint activity](activities/S01.md). [M1 lecture notes](../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md)

## Slide 23: Evidence for the Comparison

- The intended unit is an order.
- The lookup can contain several rows for one customer.
- Some eligible customers have no orders.

Identify what each statement supports before using it as a premise. Keep an observed fact, an illustrative condition, and a proposed interpretation distinct.

Source: [Midpoint activity](activities/S01.md). [M1 lecture notes](../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md)

## Slide 24: A Defensible Group Response

- Draw the intended relationship between the tables.
- Construct the smallest example that exposes a duplicate join.
- Specify checks for total revenue and the customer denominator.

Develop one connected response: the decision, its supporting comparison, and the consequence of the chosen assumption. A diagram can expose the link that needs evidence.

Source: [Midpoint activity](activities/S01.md). [M1 lecture notes](../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md)

## Slide 25: The Strongest Challenge

- Can the total be correct while revenue is assigned to the wrong customer?
- Which check would expose that error?
- What result would justify accepting the output?
- Which further premise would connect accurate revenue to customer benefit?

Give the competing argument its strongest plausible form. Explain why it would change the recommendation, and identify the premise that must be examined. An accurate total answers a measurement question. Ask what additional evidence and normative premise would justify a customer-facing policy.

Source: [Midpoint activity](activities/S01.md). [M1 lecture notes](../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md)

## Slide 26: Reasons for the Revised Decision

- A unique-key assertion tests the lookup relationship.
- Reconcile order totals before and after the join.
- Check customer assignment and missingness separately from the total.

Agreement with an aggregate is only one verification condition. Different assignment errors can cancel in a total. A robust test preserves the intended key, records unmatched accounts, and independently checks both amounts and their allocation.

Source: [Midpoint activity](activities/S01.md). [M1 lecture notes](../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md)

## Slide 27: Check the Connections

A convincing output still depends on its inputs and transformations.

![A fitted wooden joint sits beside its separated pieces, pegs, and measuring tools.](assets/inspected_joint.png)

**Image description:** A fitted wooden joint sits beside its separated pieces, pegs, and measuring tools.

An analytical result depends on joins, units, transformations, and interpretation. Independent checks should examine these connections, including a hand-calculated example.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 28: mHealth Records

- Food entries describe recorded items on observed user-days.
- The separate daily table covers only part of the food-log history.
- Reported daily calories repeat across item rows.

The released records replace user identifiers and birthdays and perturb weight values. The source daily total is distinct from the sum of item calories. Neither is a direct measure of complete usual intake.

Source: M1, Section 1.8, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 29: Join Choice Changes the Sample

Released mHealth cohort: 76,804 observed user-days.

**Figure description:** A left join retains all 76,804 user-days. Only 37,634 match the separate daily file, leaving 39,170 unmatched.

[Editable TikZ](../06_Lecture_Notes/figures/M01_mhealth_join.tex)

An inner join would remove more than half the cohort days. Missing calendar days are separate from unmatched rows in a join. The fixed cohort rule preserves within-user histories.

Source: M1, Section 1.8.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 30: Versioned Evidence

- Record model, inputs, prompts, runtime, batching, and sampling settings.
- Preserve raw outputs with the parser and scoring-rule versions.
- Use known failure cases and fresh tasks for different evaluation purposes.

A historical finding concerns the tested configuration. A current workflow can differ through the model, interface, data, or judgment rule. Chen, Zaharia, and Zou separate code formatting from correctness after postprocessing. A code generator can improve on one measure while an automated pipeline breaks on another. The documented DeepInfer deterministic recipe combines a fixed sequence seed, batch-invariant inference, and disabled variable-length draft verification. Treat this as a configuration-specific recipe. A seed alone does not establish reproducibility across arbitrary software, hardware, and scheduling changes.

Source: M1 §1.13. (Chen et al., 2024, §3.5). https://hdsr.mitpress.mit.edu/pub/y95zitmz/release/2 ../01_Resources/14_LLM_Evidence_and_Revalidation/README.md DeepSeek-AI (2026), configuration documentation. https://github.com/deepseek-ai/DeepInfer/blob/68f0edbe7f273b2465303b014a5b763b0d3643df/README.md

## Slide 31: A Reproducible Analysis

- Relative paths identify inputs and outputs.
- A fresh run reconstructs results without hidden notebook state.
- Record package versions and consequential AI contributions.

A random seed reproduces a particular random computation under a given implementation. It does not establish valid sampling or eliminate changes across software versions.

Source: M1, Section 1.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 32: Repeated Responses Change the Weight

Synthetic product ratings: two virtual personas contribute different numbers of otherwise unchanged responses.

Synthetic ratings stay fixed. Additional identical rows change representation.

**Figure description:** The dashed blue equal-persona mean stays at 3.975. The orange equal-row mean rises from 3.975 to 4.158333 as p01 supplies one to five identical responses. Persona p01 has rating 4.25 and p02 has rating 3.70; p02 supplies one response throughout.

[Editable TikZ](../06_Lecture_Notes/figures/M01_repeat_weights.tex)

A product manager must specify which unit receives equal weight. With two p01 responses and one p02 response, weighting rows equally gives 4.066667, while weighting personas equally gives 3.975. The synthetic ratings come from invented responses and fixed similarities, so repeating a row changes representation without changing either preference. Reproduce the comparison with reproduce_recommendation.py in the Reproducible Recommendations folder.

Source: M1, Section 1.15. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 33: Numerical Evidence and the Recommendation

- Recompute the table and check one calculation independently.
- Preserve persona weights, missing values, and the synthetic-data scope.
- Follow the report to its inputs, program, table, and figure.

The program recomputes four saved tables and stops if a table is missing or differs. An equality check can miss an error shared by the saved table and code, so use independent arithmetic. A pooled six-concept pattern leaves its shortlist and correlation undefined. Turning that result into a launch decision adds an unsupported inference. Re-run from the course root and example directory; the script resolves inputs relative to its own file.

Source: M1, Section 1.15. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 34: Authority Across a Campaign

Hypothetical subscription-retention campaign

- Frame: define eligible customers and a justified outcome.
- Act: separate drafts, recommendations, and account changes.
- Learn: review outcomes and decide who may revise rules.
- Evaluate enforced permissions, control, and the chosen objective.

A campaign specification identifies eligible customers, contact date, contribution horizon, costs, evidence for the untreated outcome, and a check that could reveal a wrong denominator. A randomized pilot may help resolve incremental response. It also needs an allocation of decision rights. In the hypothetical case, one customer has requested cancellation and declined further contact, while another has requested renewal options. Permission to draft a message leaves sending and account modification to be authorized separately. Use six minutes within the existing application period: two to distinguish actions and authorizations, two to compare accurate execution with customer purposes, and two to defend an arrangement and a revision condition. Automation may serve the customer by completing an authorized request promptly. The framework separates framing, acting, and learning; the course application assesses whose instruction and reasons govern each stage. Evaluate the complete deployed system: model, tools, memory, permissions, monitors, and governing institution. A bounded architecture identifies possible controls. Whether those controls work and whether the chosen objective is justified require separate support. A monitor sharing an incomplete record can repeat the planner’s error. The resource interpretation motivates this system boundary; it supplies no measured control guarantee (Krier, 2026, pp. 4–5 and 21).

Source: M1 §§1.4 and 1.25.1; M9 §§9.20.1–9.20.4. [Source guide](../01_Resources/35_Agent_Workflow_Evaluation/DECISION_RIGHTS.md). [Campaign worksheet](../07_Labs/Agent_Workflows/DECISION_RIGHTS.md). (Sebastian et al., 2026, abstract). [Intelligence, Control, and Objectives](../01_Resources/35_Agent_Workflow_Evaluation/INTELLIGENCE_AS_A_RESOURCE.md).

## Slide 35: Customer Data in an AI Workflow

- Use only data authorized for the tool and task.
- Minimize fields and use synthetic examples when they suffice.
- Check where uploads, logs, and generated files are stored.

Public availability does not establish permission for every reuse. Pseudonymized histories can retain identifying patterns. A coding request should specify the permitted input and destination before any transfer.

Source: Course agent guide and ETHICS_AND_REGULATION.md, M1.

## Slide 36: The Question Determines the Evidence

- Who will accept? Define the prediction target.
- What changes? Specify the intervention and comparison.
- Who bears a burden? Define the relevant outcome.
- What ought the firm do? Defend the governing principle.

An accurate purchase forecast can leave customer burdens and permission unresolved. Reasoning can be modeled through questions and answers (Koralus and Mascarenhas, 2013); this workflow applies that distinction to a managerial brief. Do not infer a cognitive mechanism for a particular analyst or AI system. Preserve the population, timing, units, and meaning of each result.

Source: M1 §1.20. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 37: The Observation Unit

- A product line, order, customer, and customer-month are different units.
- The key identifies one row at the intended level.
- Aggregation changes the weights used in an average.

A customer with five order lines receives five times the weight of a customer with one line in a line-level mean. Define whether the managerial comparison concerns orders or equally weighted customers.

Source: M1, Section 1.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 38: Functions and Data Contracts

- Inputs have names, types, units, and allowed missing values.
- A function returns a defined output and an exception report.
- Returns, canceled orders, and duplicate lines need explicit rules.

A numeric-looking string requires conversion before arithmetic. A negative quantity may be a legitimate return. A rule should preserve a trace from the original record to its inclusion or exclusion.

Source: M1, Section 1.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 39: Measurement and Disciplinary Authority

- Cowles adopted “Science is Measurement” in 1932 and “Theory and Measurement” in 1952.
- Managerial questions acquired disciplinary prominence; societal inquiry continued.
- Technical authority does not justify who selects the questions.

Historical records support a shift in institutional emphasis without establishing that theory or ethics disappeared. The Cowles history includes concern with structure, identification, and policy. The managerial turn in marketing gave firms a central perspective while specialized venues continued societal research. A revenue effect and an ethical justification require different premises (Christ, 1952; Wilkie and Moore, 2012). Ask what the customer can reasonably contest even if the estimate is accurate. A method earns authority over the comparison its premises support. The authority to decide which problems deserve attention requires a further argument about purposes, interests, and alternatives. M1 §1.1.1 and M9 §9.90 develop this criticism of causal curricula.

Source: ../01_Resources/46_Measurement_and_Disciplinary_History/README.md

## Slide 40: A Precise Answer Still Needs a Defended Object

- Define the person, burden, or institution invoked by the conclusion.
- Explain how the recorded variable represents that object.
- Check whether added computation addresses the missing relationship.

A recorded subscription can be measured perfectly while voluntary continuation remains unresolved. The fallacy of misplaced concreteness identifies the substitution of an abstraction for the concrete reality it represents (Whitehead, 1925). A narrow forecasting result can be useful. Ontological laziness occurs when its technical success is used to avoid examining the additional relations required by a wider claim. Ask the AI assistant for a consequential mismatch, evidence for it, the strongest reply, and a revised conclusion; verify every premise. M1 §1.24 and M9 §§9.66–9.69. Identification can be correct for a recorded account while the interpretation as voluntary continuation remains mistaken. The selection of the outcome is a conceptual and institutional decision before it is an estimation problem. Distinguish an accurate narrow result from the broader authority claimed for it. M9 §9.90.1. The supplied discussion of spreadsheets emphasizes selective representation (Muller, 2018, p. 47, quoting Levy, 1984). A dashboard can accurately count active accounts while omitting requests to leave. Identify which missing relationship or observation could change the recommendation before asking an AI assistant for a more elaborate model. The quotation was inspected through the book page, without an independent review of the original essay. M1 §1.24.1. Assess the conditional result, its applicability, and the authority to act separately. A criticism of economics teaching recognizes strong empirical research while making broader claims that its selected examples do not establish (Hauge, 2026). Ask which source passage most strongly limits the recommendation and which limits its criticism. M1 §1.24.2.

Source: ../01_Resources/48_Statistical_Virtues_and_Ontology/README.md M1 §1.24.1. ../01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md ../01_Resources/48_Statistical_Virtues_and_Ontology/ECONOMICS_AND_SCIENTIFIC_RIGOR.md

## Slide 41: What Does This Table Establish?

Invented retailer output. No customer sample or fitted model.

| 90-Day Retention | Displayed Value |
| --- | --- |
| Claimed effect | +8.00 percentage points |
| Standard error | 2.00 percentage points |
| Nominal 95% interval | +4.08 to +11.92 points |

Correct interval arithmetic supplies no evidence about actual customers.

Every number is invented directly for this exercise. The nominal interval is eight plus or minus 1.96 times two. No model was fitted and no LLM was queried. Compare this display with Exhibit B in the linked worksheet: a published comment reports no archival support for the claimed geographical restriction and participation scale of a separate Italian management study (Cantoni, 2026). The journal lists that study as retracted. The exhibits concern different settings. Spend eight minutes within the closing discussion identifying what each establishes, the next records to request, and a condition for revising a decision. Common reporting standards aid inspection and causal designs can prevent wrong attribution. Neither exhibit supplies an empirical estimate for this retailer. M1 §1.25 retains the source-to-decision diagram and its distinct evidential obligations.

Source: [Exercise and source record](../07_Labs/Philosophical_Arguments/FORM_AND_EVIDENCE.md); M9 §9.90.8.

## Slide 42: Incremental Contribution

For account $i$, compare renewal under an offer and no offer.

$$
\Delta\pi_i=m_i\{p_i(1)-p_i(0)\}-c_i
$$

Contribution $m_i$ and contact cost $c_i$ are dollars per account over the stated horizon.

The formula assumes that the offer cost can be summarized by c and that contribution already deducts relevant variable costs. A discount paid on every treated purchase requires an additional cost term.

Source: M1, Section 1.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 43: Response and Incremental Value

Synthetic accounts. Contribution is 100 dollars and contact cost is 3 dollars.

**Figure description:** Account A has treated renewal probability 0.91 and incremental contribution -2 dollars. Account B has probability 0.50 and contribution 7 dollars.

[Editable TikZ](../06_Lecture_Notes/figures/M01_response_vs_value.tex)

In this hypothetical comparison, A rises from 0.90 to 0.91 and B from 0.40 to 0.50. A has the higher response probability, but B gains more from the intervention because the untreated probability is much lower. The ranking therefore depends on whether the decision concerns response or incremental value.

Source: M1, Section 1.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 44: A Useful Revision Condition

- Name an observation that would change the recommendation.
- State who will check it and when.
- Keep the original result available for comparison.

A revision condition turns a vague commitment to learning into a decision rule. A changed effect, an unexpected customer burden, or a failed measurement assumption may each require a different response. Preserve that distinction when reviewing AI output.

Source: Marketing Analytics Lecture Notes. [M1 lecture notes](../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md)

## Slide 45: Decision Discussion

- Which customer receives the renewal offer?
- What changes if every treated renewal receives a discount?
- Which future variable would invalidate a Monday-morning forecast?

Under the stated synthetic inputs, B has higher incremental contribution. A discount paid to every renewing recipient reduces value by the treated renewal probability times the discount. A Wednesday service contact is unavailable for a Monday forecast.

Source: M1, Section 1.6, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md
