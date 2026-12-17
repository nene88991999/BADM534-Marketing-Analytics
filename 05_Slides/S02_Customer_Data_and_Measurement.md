# Marketing Dialectics and Customer Evidence

By Nathan Yang

Session 02. M2, M9. 170 minutes.

[PDF](S02_Customer_Data_and_Measurement.pdf) | [LaTeX](S02_Customer_Data_and_Measurement.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Distinguish a recorded outcome, a customer-benefit claim, and a justified action.
- Apply Kantian respect, Confucian role responsibilities, and Scanlonian reasonable rejection to a customer practice.
- Define populations, observation windows, missing states, and the limits of source evidence.
- Defend and revise a cancellation policy through evidence, objections, and feasible alternatives.

## Related Materials

- [Marketing Dialectics: Claims, Respect, Roles, and Reasons](../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md)
- [M2. Customer Data, Measurement, and Visualization](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)
- [Cancellation Records and Customer Evidence](../03_Data_and_Code/Ontology_and_Evidence/README.md)
- [Data Production and Access](../03_Data_and_Code/Data_Production/README.md)
- [Earnings Calls: Pricing Communication](../03_Data_and_Code/Earnings_Calls/README.md)
- [Causal Information and Individual Harm](../01_Resources/55_Identification_and_Consumer_Protection/CAUSAL_DESCRIPTION_GAP.md)
- [Final Project: Dialectical Investigations](../04_Assignments/Final_Project/README.md)
- [Methodological Form and Documentary Evidence](../01_Resources/55_Identification_and_Consumer_Protection/METHODOLOGICAL_FORM_AND_EVIDENCE.md)
- [Mohist Reasoning and Marketing Decisions](../01_Resources/59_Mohist_Dialectics/MARKETING_DIALECTICS.md)
- [Metrics, Statistical Rigor, and Consumer Harm](../01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md)

[Midpoint activity: Cancellation, Evidence, and Reasons](activities/S02.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Customer behavior, records, and the claim at issue |
| 20–55 | 8–16 | Dialectical foundations, respect, roles, and reasonable rejection |
| 55–75 | 17–21 | Cancellation evidence, source coverage, and responsibilities |
| 75–100 | 22–26 | Cancellation, Evidence, and Reasons |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Data artifacts, hidden states, and customer harm |
| 140–170 | 37–45 | Project inquiry, strongest objections, and reasons for revision |

## Slide 1: Marketing Dialectics and Customer Evidence

Marketing Analytics. By Nathan Yang.

## Slide 2: What Reaches the Record?

The collection process determines whose behavior becomes data.

![A fisher records a selected catch while smaller fish remain in the river.](assets/observation_net.png)

**Image description:** A fisher records a selected catch while smaller fish remain in the river.

The recorded sample depends on the collection process. The net illustrates selection into a record. In customer research, participation also depends on consent, access, and the purpose people understand. Identify who is absent and what their absence changes in the inference. The painting supplies no estimate of selection bias.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: A Customer-Activity Decision

- An mHealth manager wants to understand reduced recorded use.
- The comparison follows the same eligible customers over time.
- A missing record can reflect nonuse, incomplete observation, or data coverage.

Logging is an observable app behavior. Complete dietary consumption and health outcomes require additional measurement. A metric must state the population represented in each period.

Source: M2, Section 2.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 4: A Customer Table

- Begin with the eligible-customer roster.
- Aggregate events to the customer-period level.
- Left join the summaries to the roster.
- Fill zero only when absence has the defined meaning of no recorded event.

Starting from events omits customers with no observed events. Filling a missing nutrition measurement with zero changes its meaning. The roster and observation window establish the denominator.

Source: M2, Section 2.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 5: Two Activity Measures

Let $D_i$ be observed logging days and $T$ the calendar days in a common window.

$$
L_i=\frac{D_i}{T},\qquad \bar L=\frac{1}{N}\sum_{i=1}^{N}L_i
$$

Each eligible customer receives equal weight, including customers with no recorded days.

The mean describes recorded use per available calendar day. Averaging only customers with positive D conditions on activity and can obscure declining use.

Source: M2, Section 2.10, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 6: Conditional and Fixed Denominators

mHealth activity depends on who remains in the denominator.

**Figure description:** The figure contrasts a fixed eligible-user denominator with a denominator conditional on observed activity. The two series answer different questions.

[Editable TikZ](../06_Lecture_Notes/figures/M02_logging_denominators.tex)

The fixed cohort supports a comparison of changes in recorded use for the same customers. A conditional mean describes behavior among the customers still observed.

Source: M2, Section 2.14, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 7: Zero and Missing Describe Different States

The observation process determines whether a zero is defensible.

**Figure description:** An eligible account branches into an observed window with no event, an observed event, and an unobserved window. The last branch has an orange border.

[Editable TikZ](figures/S02_states.tex)

A missing record supports a zero only when the recording system covers the relevant period and would record the event. Failed collection and genuine inactivity can otherwise become indistinguishable. Preserve observation flags before aggregation.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 8: Information, Choice, and Justified Terms

- An available option, felt autonomy, and control over outcomes are different.
- A displayed notice leaves actual understanding to be assessed.
- Accepting tracking to retain access leaves the imposed menu open to challenge.
- Compare effective refusal, voluntary delegation, and reasons for the rule.

The hypothetical customer chooses among available alternatives. The Greater Selection distinguishes choosing a lesser harm from treating that harm as a benefit (Mòzǐ, trans. Fraser, 2020, 44.3a, printed pp. 67–68). Scanlon (1998, pp. 192–195) also distinguishes strategic agreement from reasonable justification. Examine access costs, the feasibility of a less intrusive option, and the authority to impose the menu. These traditions have distinct ethical commitments. A choice under constraint does not establish informed endorsement of the rule. Choice freedom, felt autonomy, and perceived control over outcomes have distinct meanings (Botti et al., 2023). Actual and perceived autonomy can diverge (Wertenbroch et al., 2020). A customer can feel free while lacking effective exit, or knowingly delegate a decision while retaining an override. Ask which meaning the chosen variable supports. The supplied consumer-choice excerpt questions whether information provision is sufficient under complex or demanding circumstances (Muller, 2018; page number not visible). Assess understanding, feasible action, and the work transferred to the customer. The strongest defense concerns useful information, accountability, and authority to choose. Deliberate delegation can exercise agency if its authority, conflicts, and revision arrangements are defensible. No general finding of ineffective patient empowerment is inferred from this excerpt. M9 §9.1.2; M2 §2.33.6.

Source: M9 §9.93.2. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md ; ../01_Resources/59_Mohist_Dialectics/MARKETING_DIALECTICS.md; M9 §9.1.1; Botti et al. (2023), https://doi.org/10.1002/jcpy.1325 ; Wertenbroch et al. (2020), https://doi.org/10.1007/s11002-020-09521-z M9 §9.1.2. ../01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md

## Slide 9: Evidence and Reasons for Action

A recommendation depends on factual premises and a defended principle.

**Figure description:** Factual and normative premises enter an application of a principle and an ought conclusion. A challenge returns to the premises for revision. The cancellation case is hypothetical.

[Editable TikZ](../06_Lecture_Notes/figures/M09_argument_premises.tex)

Under the hypothetical premises, a valid withdrawal and feasible secure exit support prompt cancellation when combined with a defended obligation to respect withdrawal. Evidence establishes neither the normative premise nor its application by itself. Invite a challenge to the factual claim of feasibility and to the proposed principle. Compare a mandatory offer sequence with prompt secure cancellation and an optional offer. A serious defense concerns accidental cancellation, service continuity, and security. An objection concerns time, unwanted charges, and interference with a settled refusal. Investigate whether a less burdensome secure alternative is feasible. The optional discussion in Collection 61 develops this hypothetical comparison.

Source: M9 §9.30.3. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md; M9 §9.1.1; ../01_Resources/61_Philosophy_and_Consumer_Research/DISCUSSION.md

## Slide 10: An Objection Can Change the Question

Recommendation systems: compare claims about clicks with customers’ considered goals.

Competing conclusions can depend on the same unsupported premise.

**Figure description:** Two opposed claims share an assumption about observed behavior. Criticism of that assumption redirects inquiry toward the customer’s purposes and ability to choose.

[Editable TikZ](../06_Lecture_Notes/figures/M09_shared_premise.tex)

In this marketing analogy, both an enthusiastic and a hostile interpretation can assume that observed behavior fully represents a customer’s ends. Examine that shared premise before choosing a side. Kant’s transcendental dialectic concerns the limits of theoretical reason; a disputed business metric is not itself a transcendental antinomy. The Lesser Selection warns that similar expressions can have different grounds (Mòzǐ, trans. Fraser, 2020, 45.1c–e). Compare a salesperson remembering a request with cross-service tracking: specify similarities and differences in persistence, visibility, and refusal. A shared label does not validate the analogy.

Source: M9 §§9.2.2–9.3. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md ; M9 §9.93.1; ../01_Resources/59_Mohist_Dialectics/MARKETING_DIALECTICS.md

## Slide 11: Respect for Persons

- State the practice’s circumstances, action, and purpose.
- Examine what customers understand and whether they can refuse or revise a choice.
- Justify treatment of customers as people with ends of their own.

The humanity formulation concerns treating persons as ends and never merely as means (Kant, 1785, 4:429). Mutually useful exchange can respect both parties. Concealed terms or an obstructed refusal require a different assessment. The maxim should describe the actual practice accurately. Observed clicks do not supply a complete measure of autonomy.

Source: M9 §9.4; Kant (1785), 4:421–429. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 12: Roles, Trust, and Truthful Challenge

- What responsibilities follow from calling a team customer care?
- Do its incentives support the service it promises?
- Can an employee raise evidence that challenges a profitable practice?

The course’s Confucian application examines role responsibilities, trustworthiness, and truthful challenge through Analects 2.22, 13.3, 13.23, and 14.22. It asks whether names, incentives, and conduct support a relationship worthy of trust. Explain why a proposed role responsibility is justified and how those affected can question it. These arguments have a different foundation from Kantian autonomy.

Source: M9 §9.11. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 13: Reasons for Rejecting a Principle

Subscription cancellation: compare mandatory retention talks with optional offers after a valid exit request (Scanlon, 1998).

Compare affected positions and feasible alternatives; answer the strongest objection.

**Figure description:** Two columns compare mandatory retention with prompt secure exit. Each considers customer reasons alongside security and service interests. A surviving objection leads to revision of the alternative.

[Editable TikZ](../06_Lecture_Notes/figures/M09_reasonable_rejection.tex)

Reasonable rejection is a judgment about reasons under principles of general regulation (Scanlon, 1998). It is not a vote or an automatic veto. In this hypothetical case, optional offers preserve persuasion without imposing it as a condition of exit. The comparison assumes necessary protections can be supplied at reasonable cost. A surviving objection requires revising the alternative or the conclusion.

Source: M9 §§9.30–9.32; selected readings on reasons and stakeholder obligations. ../01_Resources/15_Marketing_Dialectics/07_Stakeholders_and_Reasons/README.md

## Slide 14: A Serious Reply and a Feasible Alternative

- Consider fraud prevention, account continuity, and service costs.
- Compare mandatory persuasion with secure exit and an optional offer.
- Revise the judgment if a consequential premise fails.

Reasonable rejection requires comparing reasons under feasible principles (Scanlon, 1998). A customer’s objection deserves an argument, and a security justification needs evidence connecting the burden to protection. Preserve the strongest relevant interests on both sides. Neither an aggregate profit total nor an unsupported accusation settles the judgment.

Source: M9 §§9.30–9.32. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 15: Cancellation Evidence and the Review Queue

The available records support classification, checks, and a bounded service decision.

**Figure description:** A recorded request is classified as a service record and checked for identifiers, time, and cutoff. Accepted requests are compared with dated state evidence. A request without an accepted confirmation enters review; missing confirmation alone does not prove active status.

[Editable TikZ](../06_Lecture_Notes/figures/M01_cancellation_evidence.tex)

The synthetic January 31 cutoff excludes a later confirmation. Keep raw rows, accepted unique events, requests, and the complete subscription roster separate. The operational conditions are implemented directly in Python; an OWL reasoner is outside this implementation.

Source: M1 §1.16 and M2 §2.25. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 16: Which Cancellation Share?

| Evidence or Rule | Count | Denominator |
| --- | --- | --- |
| Accepted unique events | 4 | 8 raw rows |
| Recorded cancellations | 1 | 4 subscriptions |
| Requests counted as completion | 2 | 4 subscriptions |
| Request needing review | 1 | 2 valid requests |

Synthetic January 31 report: the definition changes 25% to 50%.

The four omitted rows are one extra duplicate, one missing timestamp, one confirmation after the cutoff, and one confirmation before its request. The accepted cancellation belongs to s2. Request r1 for s1 remains unresolved in the available evidence. The active observation for s3 is dated; s4 is unknown. Absence of accepted evidence does not establish failure outside the file.

Source: M1 §1.16 and M2 §2.25. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 17: Earnings Calls: Missing Text and Zero Matches

- A communications team wants a complete reading population.
- One supplied call has 53 turns but zero recorded words.
- Retain the call as unknown and preserve firms with no matches.

The roster contains 123 firms, of which 122 have supplied calls; Winmark has none. The empty Dollar Tree call supplies no evidence about whether pricing language was used, whereas an observed call with zero matches has been searched. Treating both as zero would combine missing evidence with an observed absence of dictionary matches.

Source: M2, Section 2.19, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 18: Selecting Matches Changes the Denominator

Earnings-call text: count calls mentioning pricing language within the full corpus and the retrieved subset.

The same 112 positive calls, with two different populations.

**Figure description:** The full observed-call rate is 112/2,325 = 4.82%. Restricting the denominator to 445 calls with any core or broad match produces 25.17%.

[Editable TikZ](../06_Lecture_Notes/figures/M02_calls_denominator.tex)

Start with the call table and aggregate match occurrences before joining. The conditional rate among retrieved documents overstates the overall language frequency when presented without its selected denominator.

Source: M2, Section 2.19, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 19: A Conflict Needs a Responsibility

- Identify the duty or public commitment at issue.
- Connect a commercial interest to the judgment it could distort.
- Examine the strongest reply and the evidence needed to decide.

A project using retailer calls or public lobbying disclosures can trace a documented position to a commercial interest and an alleged responsibility. Opposed interests alone do not establish a conflict of interest. Public spending and language counts do not establish customer harm or improper influence. A source-based argument identifies the responsibility and assesses the mechanism threatening it. The project guide supplies research routes and source distinctions.

Source: M9 §9.45; [Final project description](../04_Assignments/Final_Project/README.md).

## Slide 20: A Data Dictionary for Decisions

- State the unit, key, timing, and units of each variable.
- Record source versions and transformation rules.
- Separate observed values, calculated quantities, and imposed assumptions.

A reader should be able to trace a plotted rate to its numerator and denominator without guessing the meaning of a field name.

Source: M2, Section 2.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 21: Privacy and Collection Choices

- Collect the fields needed for the stated decision.
- Retain source permissions and deletion or retention conditions.
- Check whether a linkage increases the risk of identifying a person.

Combining datasets can change what can be inferred even when each file omits names. Data minimization is part of the analytical design, and dataset-specific restrictions remain applicable.

Source: ETHICS_AND_REGULATION.md, M2.

## Slide 22: Cancellation, Evidence, and Reasons

- A hypothetical manager treats continued payment after an exit request as customer satisfaction.
- Use the synthetic cancellation records to assess that inference.
- Defend a policy for verified requests and unresolved cases.

The source example has four subscriptions and two valid requests. One request has an accepted cancellation and one needs review at the January 31 cutoff. The manager’s satisfaction claim is a hypothetical claim for discussion. The records alone do not establish why any customer remains subscribed.

Source: [Midpoint activity](activities/S02.md). M2 §2.25 and M9 §§9.1–9.4, 9.11, 9.30. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 23: Evidence and Proposed Principles

- Distinguish a request, a completed action, and an unknown state.
- For policy comparison, assume a valid request and feasible secure exit.
- Compare required persuasion with an optional retention offer.

Separate the synthetic source records from the stipulated conditions of the policy comparison. Feasible secure exit is an assumption for the ethical argument. Evidence about its cost or security could require revising that premise.

Source: [Midpoint activity](activities/S02.md). M2 §2.25 and M9 §§9.1–9.4, 9.11, 9.30. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 24: A Defensible Group Response

- State a claim the records support and its population.
- Defend a principle using customer and provider reasons.
- Recommend an action and identify its strongest objection.

Use the request roster to explain whose experience enters the rate. State a normative premise openly. A Kantian, Confucian, or Scanlonian argument should explain its particular philosophical grounds and how they support the recommendation.

Source: [Midpoint activity](activities/S02.md). M2 §2.25 and M9 §§9.1–9.4, 9.11, 9.30. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 25: The Strongest Challenge

- Could missing confirmation reflect a recording problem?
- Which security need would justify the proposed burden?
- What evidence or reason would change your recommendation?

Examine the accusation and the business justification under the same evidentiary standard. Unknown status supports follow-up. It does not independently demonstrate obstruction or consent. Compare legitimate safeguards with the specific retention burden.

Source: [Midpoint activity](activities/S02.md). M2 §2.25 and M9 §§9.1–9.4, 9.11, 9.30. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 26: A Revised Policy and Its Reasons

- Report completed and unresolved requests separately.
- Distinguish customer intent from continued billing.
- Defend the feasible alternative and preserve a condition for revision.

Under the hypothetical assumptions of a valid request and feasible secure exit, students may defend prompt cancellation with an optional offer. They must state why the principle is justified and answer the strongest objection. Assess each conclusion by its supporting premises and reasons.

Source: [Midpoint activity](activities/S02.md). M2 §2.25 and M9 §§9.1–9.4, 9.11, 9.30. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 27: Access to the Record

A public claim can rest on evidence that outsiders cannot inspect.

![Records and a key sit inside a locked glass cabinet; the reading tray outside is empty.](assets/restricted_record.png)

**Image description:** Records and a key sit inside a locked glass cabinet; the reading tray outside is empty.

Access restrictions determine who can inspect a record, reproduce a transformation, and challenge an interpretation. Public confidence also depends on the institutions governing access.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 28: Application Activity and Customer Needs

Digital service design: geographic indices summarize application use on consenting Windows devices.

Geographic application use and individual service outcomes have different observation units.

**Figure description:** Consenting Windows devices contribute category minutes to private geographic indices. Direct evidence on customer tasks separately informs service design.

[Editable TikZ](../06_Lecture_Notes/figures/M02_digital_measurement.tex)

A retailer deciding between digital and assisted service needs evidence about requested tasks, devices, and outcomes. The source observes consenting consumer Windows devices from October 2022 to March 2023. Browser categories mix many tasks. Public indices do not establish an individual customer’s skill, wishes, or authorization.

Source: (Pereira et al., 2026); original course calculations. ../01_Resources/38_Digital_Usage_and_Inclusion/README.md

## Slide 29: A Reproducible Published Calculation

- Equation S1 gives MCI 6.4765 for illustrative device 1.
- The source table prints 4.46; a natural-log calculation reproduces it.
- The private production convention remains unresolved.

The complete Python in M2 §2.27 preserves the source’s rounded category weights and three illustrative minute vectors. Natural logs of positive minutes, with zero at zero minutes, match all three displayed values to two decimals. The weights sum to 0.996. This is a check of the worked example, not a reconstruction of private telemetry. Minute weights also change the aggregate from 3.6733 to 3.6304.

Source: (Pereira et al., 2026); original course calculations. ../01_Resources/38_Digital_Usage_and_Inclusion/README.md

## Slide 30: An Unchanged Price Can Accompany a Higher Bill

Household electricity: price per MWh and the monthly bill measure different objects.

Synthetic monthly comparison: 1,000 accounts, matched revenue, sales, and account-months.

**Figure description:** Realized price times average usage equals the average bill. The unit price stays at USD 100 per MWh while usage rises from 1.0 to 1.1 MWh per account-month; the bill rises from USD 100 to USD 110.

[Editable TikZ](../06_Lecture_Notes/figures/M02_price_and_bill.tex)

Ask for a prediction before revealing the product. Changing price to 125 and usage to 0.8 gives a bill of 100. The accounting identity concerns matched customer classes and periods. Causal attribution needs a counterfactual; household affordability also requires resources and needs.

Source: M2 §2.29. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md; ../08_Wiki/pilot/LESSON.md

## Slide 31: A Percentage Needs Its Reference Value

- Reported rounded scores: 78% and 67%.
- Difference: 11 percentage points.
- Relative increase: 11 divided by 67, or about 16.42%.

The Google announcement uses percentage points in its opening and percent in a later result bullet. Preserve the denominator when restating the magnitude. Rounded scores support arithmetic; participant records and a sampling design would be needed to reconstruct uncertainty.

Source: M2, Section 2.29, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 32: A Record Has an Institutional History

Collection and release choices affect which claims can be checked.

**Figure description:** Customer actions pass through a collection rule into records. Institutional purposes influence collection and storage; release precedes a public claim.

[Editable TikZ](figures/S02_artifact.tex)

A dataset is created through definitions, instruments, and institutional decisions. A faithfully stored value can therefore be incomplete evidence for a different question. Restricted release changes who can inspect the transformation. This application of artifactual analysis concerns the record and its authority (Thomasson, 1999; Longino, 1990).

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 33: The Same Public File Can Support Opposite Worlds

Household electricity: two synthetic populations release identical records for half their households.

Synthetic: 400 households per world; monthly effects in USD.

**Figure description:** A and B are identical in both releases: 200 households with effects of minus 10. The unreleased 200 have effects of plus 30 in H and minus 10 in L. Full-population means are plus 10 and minus 10.

[Editable TikZ](figures/selected_evidence.tex)

In both constructed worlds, all current bills are recorded internally and all other causes of bills are held fixed, so the prior bill equals the current no-project bill. This setup grants identification within each population and isolates which records are released. Weighting can adjust positive inclusion probabilities, but a stratum with zero probability of release contributes no observed outcomes to recover. M2 §2.31 supplies the complete program, positive-inclusion comparisons, and support bounds.

Source: M2 §§2.30–2.31. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 34: Events, Records, and Dataset Versions

Synthetic subscription history: changing the representation changes the available question.

**Figure description:** An event becomes a record and then a dataset version. Two files can encode the same keyed records with different bytes. A subscription-status claim leaves consent unresolved.

[Editable TikZ](../06_Lecture_Notes/figures/M02_artifact_identity.tex)

Artifact creation involves intended features and sufficient success in realizing them (Thomasson, 2003, 2014). A valid table can contain false entries; an accurate entry can support a narrow claim while leaving a broader interpretation unjustified. Row order is irrelevant under this example’s declared identity rule. A file hash checks bytes, while evidence about the event is needed to check the record. The complete Python program appears in M2 §2.34. A research interview and an investor call also depend on audiences, questions, recording, and release rules. M2 §2.33.4 and M5 §5.14.5 trace these choices without identifying construction with falsehood (Thomasson, 1999).

Source: M2 §§2.33–2.34. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 35: Retention and Pending Cancellation

| Synthetic Quantity | Count | Denominator |
| --- | --- | --- |
| Retained accounts | 5 | 6 initial accounts |
| Pending requests | 3 | 4 submitted requests |
| Pending among retained | 3 | 5 retained accounts |

Accurate retention can conceal unresolved requests when used as a success metric.

All six synthetic accounts are initially subscribed. Four submit requests; one completes before February 1, 2027 at 00:00 UTC; three remain pending. No other opening or closure occurs. Retention is 83.33%, pending among requests is 75%, and pending among retained is 60%. Administrative retention is compatible with unresolved requests. This does not identify the cause of delay or the causal effect of an interface. Compare the V1 and V2 files and explain why accurate status prediction cannot establish voluntary loyalty. A closure or retention target can displace the customer outcome it is supposed to represent (Muller, 2018, pp. 23–25). Preserve the original requests and unresolved status. The same logic applies when a missing statistical flag is recoded as an unharmed customer; M2 §2.33.5.

Source: M2 §§2.33–2.34. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 36: What Does the Success Metric Leave Out?

- Name the customer interest and the population represented.
- Preserve unresolved complaints and the rule used to classify them.
- Check whether fewer flags reflect better outcomes or a changed threshold.

If only average revenue per kWh qualifies as evidence of electricity harm, concerns about bills, consumption sacrifice, and future charges can lose standing before estimation. A missing record leaves an empirical gap; it does not remove the underlying interest. Bills and latent tastes remain empirical objects, distinct from the Kantian question of free moral agency. M2 §2.32 connects measurement choices to M9 §9.56. The Wire illustrates institutional pressure to improve recorded performance. Its use here motivates an assessment of metric substitution; it supplies no finding of deceptive intent. Muller (2018, pp. 23–25) distinguishes easy measurement, standardization, selection, omission, and cheating. M2 §2.33.5 and M9 §9.57.7.

Source: M2 §2.33.5; Muller (2018), pp. 23–25. ../01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md

## Slide 37: A Reproducible Result Can Have Unreliable Inputs

- Preserve the source, codebook, versions, and formatting.
- Verify quantities and the documented assignment process.
- Inspect the relation between the artifact and its claimed events.

The public insurance workbook is a challenged artifact from a retracted study. Its 13,488 policy rows do not establish actual customer behavior. The exercise independently examines selected descriptive patterns and supplies complete Python. A separate published comment on Italian management training reports no support for its claimed geographical restriction and participation scale (Cantoni, 2026, abstract). The AER lists a retraction. These are challenges to the documentary premises of a design, distinct from the insurance-workbook patterns. Return to the Session 1 exercise: reproduction, source verification, causal interpretation, and justification require separate evidence. The published record does not establish individual intent. M9 §9.90.8.

Source: M2 §2.35; M9 §9.84. ../03_Data_and_Code/Research_Integrity/README.md [Documentary case and inspection scope](../01_Resources/55_Identification_and_Consumer_Protection/METHODOLOGICAL_FORM_AND_EVIDENCE.md).

## Slide 38: Rounding and the History of a Record

Archived car-insurance data: inspect mileage records before accepting a claim about honest reporting.

Car 1 only; 6,744 archived policies per bar.

**Figure description:** Calibri baseline has 27.94 percent multiples of 100 miles; its later reading has 1.25 percent. Cambria values are 1.17 and 1.01 percent.

[Editable TikZ](figures/S02_rounding.tex)

The common denominator and car restriction make the comparison explicit. Formatting is preserved and checked. Collection modes could affect rounding, so the pattern is examined with joint matches and provenance. It is not an automatic verdict about a person.

Source: M2 §2.35; M9 §9.84. ../03_Data_and_Code/Research_Integrity/README.md

## Slide 39: Investigate the Joint Pattern

- Use the 44 policies with all four baseline slots observed.
- All 22 Calibri records have one close Cambria candidate.
- Ask which documented process could generate the joint evidence.

The candidate rule requires all four Cambria minus Calibri offsets to be between zero and 1,000 miles. The program uses missing values as missing and does not annualize unknown intervals. These counts describe the archive and provide no calibrated probability of fraud or personal attribution.

Source: M2 §2.35; M9 §9.84. ../03_Data_and_Code/Research_Integrity/README.md

## Slide 40: An Investigation That Can Change Its Conclusion

- Trace a retailer statement or lobbying position to its source.
- Identify the customer burden and the responsibility being claimed.
- Retain contrary evidence and assess a feasible alternative.

Students can begin a dialectical project before advanced estimation. A source register, a defensible interpretation, and an argument open to criticism are substantive progress. Later text, regression, and causal modules can refine claims when their assumptions and data fit the question. The initial suspicion remains a proposition to investigate.

Source: [Final project description](../04_Assignments/Final_Project/README.md). M9 §§9.3, 9.45. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md

## Slide 41: The Event and the Recording Date

- An action can precede its recorded timestamp.
- Delayed recording can move activity across periods.
- Align the measurement window with the decision.

A cancellation request, its processing time, and the end of billing are different events. Selecting the convenient timestamp can change measured retention and the customer’s apparent behavior. Define the event before calculating a duration.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 42: A Valid Field Can Represent the Wrong Object

- A complete field can still represent the wrong customer outcome.
- Accurate renewal prediction leaves voluntary continuation unresolved.
- Specify the recorded target, treatment versions, and intended construct.

Schema validity confirms a data format. Construct validity concerns whether the measured object supports the substantive claim. An average price across a utility’s customers does not, by itself, bound a household’s total obligation or its distribution. Similarly, the effect on an active-account field can leave voluntary continuation unresolved when cancellation requests remain pending. The criticism concerns the substantive interpretation of a valid estimate. Examine the institutional procedure producing each field and the persons excluded from it. M2 §2.1 and M9 §9.90.1. A recommendation field may merge sponsored placement and a customer-requested reminder. A coarse treatment needs either outcome equivalence across versions or a specified rule assigning them. A new version mix changes the policy target. M2 §2.1.1 applies the abstraction discussion in Ibeling and Icard (2023, §1.3). M2 §2.33.8 applies the measurement distinction to paid renewal and pricing statements. Verify cancellation requests and product timing before interpreting either field as the intended customer construct (Hardt and Recht, 2022, chapters 4 and 8).

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md) [Treatment abstractions](https://proceedings.neurips.cc/paper_files/paper/2023/file/fd83f4e0dcaf1c64ea15bbb1695bb40f-Paper-Conference.pdf). [Prediction and action guide](../01_Resources/48_Statistical_Virtues_and_Ontology/PATTERNS_PREDICTIONS_AND_ACTIONS.md).

## Slide 43: Who Defines and Uses the Measure?

- State the decision and the consequences attached to the score.
- Include practitioner knowledge and affected customers.
- Retain a way to challenge and correct the classification.

A hypothetical complaint-closure rate can diagnose delays or determine bonuses. Its formula can stay fixed while its use changes service, case selection, and recording. Improved service is a competing explanation for a higher score. Preserve unresolved cases, repeated contacts, and evidence of customer outcomes. Practitioner knowledge can reveal case complexity; customer accounts can reveal an unresolved burden. Participation does not guarantee validity. Compare the costs of collection and displaced work with the information needed for the decision, including the costs of going without standardized measurement. M2 §2.33.7; Muller (2018), chapter 16, pp. 177–181.

Source: M2 §2.33.7; Muller (2018), pp. 177–181. ../01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md

## Slide 44: An Unknown State Remains Informative

- Preserve unresolved status separately from success and failure.
- Report how many eligible records remain unresolved.
- Ask whether resolution differs across customer groups.

Combining unresolved cases with successes mechanically improves a completion rate. Removing them can instead select a more favorable sample. The uncertainty belongs in the reported comparison until the missing state is resolved.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 45: Defend a Customer Policy

- Which inference survives assessment of the records?
- Which principle survives the strongest objection?
- What further inquiry or action do those reasons support?

Ask each group to distinguish uncertainty about an empirical premise from disagreement about a principle. A decision can narrow a claim, request evidence, redesign a process, or permit a practice under stated conditions. Preserve the reasons for revising it.

Source: M9 §§9.12, 9.30. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md
