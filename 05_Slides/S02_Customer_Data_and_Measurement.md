# Customer Data and Measurement

By Nathan Yang

Session 02. M2. 170 minutes.

[PDF](S02_Customer_Data_and_Measurement.pdf) | [LaTeX](S02_Customer_Data_and_Measurement.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Define populations, denominators, cutoffs, and administrative events.
- Distinguish missing values, zeros, unmatched records, and changing coverage.
- Trace recording and access rules from events to released claims.
- Preserve corrections and assess reliability independently of reproducible arithmetic.

## Related Materials

- [M2. Customer Data, Measurement, and Visualization](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)
- [Cancellation Records and Customer Evidence](../03_Data_and_Code/Ontology_and_Evidence/README.md)
- [Data Production and Access](../03_Data_and_Code/Data_Production/README.md)
- [Earnings Calls: Pricing Communication](../03_Data_and_Code/Earnings_Calls/README.md)
- [Causal Information and Individual Harm](../01_Resources/55_Identification_and_Consumer_Protection/CAUSAL_DESCRIPTION_GAP.md)

[Midpoint activity: A Cancellation Rate with an Honest Denominator](activities/S02.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Decision and conceptual comparison |
| 20–55 | 8–16 | Mechanism and evidence |
| 55–75 | 17–21 | Interpretation and competing explanations |
| 75–100 | 22–26 | A Cancellation Rate with an Honest Denominator |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Application and substantive consequences |
| 140–170 | 37–45 | Justification, challenge, and decision |

## Slide 1: Customer Data and Measurement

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

## Slide 8: Repeated Totals

- An item row can contain a copied daily total.
- Five copies of 1,132.79 sum to 5,663.95.
- The item-calorie sum on that example day is 1,132.7852.

The five-fold inflation follows from repeated measurement fields, not a nutritional mechanism. One daily value can be retained after checking agreement within the user-day. Small rounding differences do not justify ignoring larger discrepancies.

Source: M1, Section 1.8, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 9: Structural Errors and Review Flags

- A duplicate daily key violates a one-row-per-day contract.
- Equal item descriptions can represent repeated servings.
- An extreme value warrants review under a stated rule.

Timestamp and meal identifiers are absent from the selected equality fields in the mHealth assessment. Dropping all equal records would impose a particular event definition. Preserve source values and add explicit flags.

Source: M1, Section 1.8.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M01_Marketing_Analytics_and_Python.md

## Slide 10: Cohorts and Customer Age

- Group customers by a defined entry period.
- Compare the same time since entry.
- Mark later outcomes as unobserved when the horizon has not elapsed.

A recent cohort has no twelve-month outcome yet. Treating that cell as zero creates false attrition. The event defining entry must also remain stable across cohorts.

Source: M2, Section 2.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 11: Retention Has a Triangular Support

Synthetic cohort structure. Blank cells have no elapsed follow-up.

**Figure description:** Older cohorts have more observable follow-up periods. The upper-age cells for recent cohorts remain unobserved because those cohorts have not reached those ages.

[Editable TikZ](../06_Lecture_Notes/figures/M02_cohort_triangle.tex)

Calendar time, tenure, and acquisition cohort are different dimensions. A comparison at fixed tenure avoids giving newer customers shorter opportunities to remain active.

Source: M2, Section 2.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 12: McBroken as a Measurement Case

- The records describe ice-cream ordering availability.
- A missing snapshot has an unknown status.
- Restaurant coverage and status recognition can change over time.

Order unavailability can reflect conditions besides a verified mechanical breakdown. A parser must distinguish known available, known unavailable, and unrecognized states. The source assessment and data dictionary define those categories.

Source: M2, Section 2.16, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 13: Coverage Changes the Percentage

McBroken comparisons preserve the observed-store denominator.

**Figure description:** The figure separates changing national coverage from comparisons on common observed support. Missing dates and unrecognized statuses do not become observed availability.

[Editable TikZ](../06_Lecture_Notes/figures/M02_mcbroken_coverage.tex)

A change in the set of included restaurants can change the national share without a within-restaurant change. Common-support comparisons answer a narrower population question.

Source: M2, Section 2.16.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 14: Identity Across Files

- A restaurant address is a candidate key that requires checks.
- Standardizing spelling can repair formatting differences.
- Overaggressive matching can merge separate locations.
- A location match leaves ownership and responsibility to be established.

Track duplicates before and after normalization. Location identity and status measurement are separate tasks. A unique normalized string does not alone prove a unique physical establishment. Define the relation claimed alongside the matching rule. An exact address match does not identify a legal owner or operator without additional evidence (M2 §2.33.3).

Source: M2 §§2.16.2 and 2.33.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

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

## Slide 19: AI Review of a Parser

- Supply the allowed statuses and a tiny labeled example.
- Require an explicit unknown category for new statuses.
- Compare parsed totals with an independently calculated source total.

A program that treats every unrecognized status as available can create artificial improvements. A counterexample containing a new status tests this failure directly.

Source: M2, Section 2.16.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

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

## Slide 22: A Cancellation Rate with an Honest Denominator

- A subscription manager wants to report successful cancellation. The file contains requests, completed actions, pending requests, and accounts whose observation window is incomplete.
- Which accounts belong in the cancellation-rate denominator, and which outcomes remain unknown?
- Discuss in a small group and give one reason for your initial judgment.

A subscription manager wants to report successful cancellation. The file contains requests, completed actions, pending requests, and accounts whose observation window is incomplete.

Source: [Midpoint activity](activities/S02.md). [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 23: Evidence for the Comparison

- A request date differs from a completed cancellation date.
- Pending status is observed uncertainty.
- An incomplete window supplies no completed outcome.

Identify what each statement supports before using it as a premise. Keep an observed fact, an illustrative condition, and a proposed interpretation distinct.

Source: [Midpoint activity](activities/S02.md). [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 24: A Defensible Group Response

- Define the event and eligible starting population.
- Specify how pending and incomplete cases enter the report.
- Write a claim supported by the proposed rate.

Develop one connected response: the decision, its supporting comparison, and the consequence of the chosen assumption. A diagram can expose the link that needs evidence.

Source: [Midpoint activity](activities/S02.md). [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 25: The Strongest Challenge

- What happens if pending requests are dropped?
- Could processing delays differ by customer group?
- Which additional record would resolve the ambiguity?

Give the competing argument its strongest plausible form. Explain why it would change the recommendation, and identify the premise that must be examined.

Source: [Midpoint activity](activities/S02.md). [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 26: Reasons for the Revised Decision

- Keep the request roster and observation window explicit.
- Report unresolved cases alongside completed outcomes.
- A completion rate alone leaves the burden of delay unresolved.

The denominator determines whose experience counts. Pending requests require follow-up or a clearly defined observation horizon. The report should separate operational completion from customers’ time, continued payments, and ability to leave.

Source: [Midpoint activity](activities/S02.md). [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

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

Artifact creation involves intended features and sufficient success in realizing them (Thomasson, 2003, 2014). A valid table can contain false entries; an accurate entry can support a narrow claim while leaving a broader interpretation unjustified. Row order is irrelevant under this example’s declared identity rule. A file hash checks bytes, while evidence about the event is needed to check the record. The complete Python program appears in M2 §2.34.

Source: M2 §§2.33–2.34. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 35: Retention and Pending Cancellation

| Synthetic Quantity | Count | Denominator |
| --- | --- | --- |
| Retained accounts | 5 | 6 initial accounts |
| Pending requests | 3 | 4 submitted requests |
| Pending among retained | 3 | 5 retained accounts |

Same events and cutoff; each denominator answers a different question.

All six synthetic accounts are initially subscribed. Four submit requests; one completes before February 1, 2027 at 00:00 UTC; three remain pending. No other opening or closure occurs. Retention is 83.33%, pending among requests is 75%, and pending among retained is 60%. Administrative retention is compatible with unresolved requests. This does not identify the cause of delay or the causal effect of an interface. Compare the V1 and V2 files and explain why accurate status prediction cannot establish voluntary loyalty.

Source: M2 §§2.33–2.34. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 36: A Definition of Harm Selects Evidence

- Name the interest: expenditure, access, dependence, or authority.
- Define the record and population that represent that interest.
- Explain what the proposed decision requires beyond the recorded variable.

If only average revenue per kWh qualifies as evidence of electricity harm, concerns about bills, consumption sacrifice, and future charges can lose standing before estimation. A missing record leaves an empirical gap; it does not remove the underlying interest. Bills and latent tastes remain empirical objects, distinct from the Kantian question of free moral agency. M2 §2.32 connects measurement choices to M9 §9.56.

Source: ../01_Resources/47_Evidence_Standards_and_Error_Costs/README.md

## Slide 37: A Reproducible Result Can Have Unreliable Inputs

- Preserve the source, codebook, versions, and formatting.
- Reconcile recorded quantities before estimating an effect.
- Inspect the relation between the artifact and its claimed events.

The public insurance workbook is a challenged artifact from a retracted study. Its 13,488 policy rows do not establish actual customer behavior. The exercise independently examines selected descriptive patterns and supplies complete Python.

Source: M2 §2.35; M9 §9.84. ../03_Data_and_Code/Research_Integrity/README.md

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

## Slide 40: Records and Corrections

- Keep source, calculation, claim, and decision records separate.
- A correction identifies the earlier decision and the reason for change.
- A checksum identifies bytes; the claim still needs support.

The original program creates a fictional decision, rejects an overwrite through exclusive file creation, and retains a superseding decision. This demonstrates preservation within that function. Deployment permissions are needed to prevent other writers from bypassing it. An accepted decision is an institutional artifact whose existence does not establish the truth of its contents.

Source: M2, Section 2.36. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md; M9, Section 9.85, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md; original teaching example: ../03_Data_and_Code/Evidence_Governance/README.md

## Slide 41: The Event and the Recording Date

- An action can precede its recorded timestamp.
- Delayed recording can move activity across periods.
- Align the measurement window with the decision.

A cancellation request, its processing time, and the end of billing are different events. Selecting the convenient timestamp can change measured retention and the customer’s apparent behavior. Define the event before calculating a duration.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 42: A Valid Field Can Represent the Wrong Object

- A complete value can still represent the wrong outcome.
- One treatment label can merge different service policies.
- Specify the versions and the intervention the field represents.

Schema validity confirms a data format. Construct validity concerns whether the measured object supports the substantive claim. An average price across a utility’s customers does not, by itself, bound a household’s total obligation or its distribution. Similarly, the effect on an active-account field can leave voluntary continuation unresolved when cancellation requests remain pending. The criticism concerns the substantive interpretation of a valid estimate. Examine the institutional procedure producing each field and the persons excluded from it. M2 §2.1 and M9 §9.90.1. A recommendation field may merge sponsored placement and a customer-requested reminder. A coarse treatment needs either outcome equivalence across versions or a specified rule assigning them. A new version mix changes the policy target. M2 §2.1.1 applies the abstraction discussion in Ibeling and Icard (2023, §1.3).

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md) [Treatment abstractions](https://proceedings.neurips.cc/paper_files/paper/2023/file/fd83f4e0dcaf1c64ea15bbb1695bb40f-Paper-Conference.pdf).

## Slide 43: Responsibility for a Definition

- Identify who chose the recording rule.
- Examine whose costs remain unrecorded.
- Specify a feasible correction or supplementary record.

Definitions can serve operational purposes and still provide incomplete evidence for public claims. Responsibility concerns the decision to use a particular record for a particular inference, as well as the original collection choice.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 44: An Unknown State Remains Informative

- Preserve unresolved status separately from success and failure.
- Report how many eligible records remain unresolved.
- Ask whether resolution differs across customer groups.

Combining unresolved cases with successes mechanically improves a completion rate. Removing them can instead select a more favorable sample. The uncertainty belongs in the reported comparison until the missing state is resolved.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 45: Measurement Discussion

- Could recorded activity rise because low-activity users disappear?
- Would deleting unmatched days change the target population?
- What evidence would establish a mechanical failure?

Conditioning on observed users can raise activity among those remaining. An inner join changes the observed food-log population. A verified failure diagnosis requires information beyond online ordering availability.

Source: M2, Section 2.16, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md
