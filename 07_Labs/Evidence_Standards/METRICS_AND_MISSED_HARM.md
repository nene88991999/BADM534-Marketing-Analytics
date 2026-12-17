# Metrics, Missed Harm, and the Use of Rigor

By Nathan Yang

This is optional ungraded practice. Allow 25–35 minutes after reading M6 §6.46 and M9 §9.57. A retailer proposes using fewer statistical flags as evidence that its pricing has become safer. Assess that claim and defend a rule for investigating customer complaints.

## Prepare the Course Context

Give your LLM the current `course.json`, `AGENTS.md`, this worksheet, [Metrics, Statistical Rigor, and Consumer Harm](../../01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md), and the [method crosswalk](../../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/METHOD_CROSSWALK.md). Include the relevant notes and the executable `harm_elasticity.py` file. Use public course materials and synthetic outputs. Preserve the model name, date, prompts, sources inspected, and your corrections. Follow any subsequently released assessment-specific AI rules.

Ask the LLM to list the supplied files and identify inaccessible sources. Its claim to have read a link is not verification. Open any source used for a substantive attribution and check the relevant passage yourself.

## Reproduce the Comparison

From the repository root, run:

```sh
python3 03_Data_and_Code/Heterogeneity_and_Consumer_Protection/harm_elasticity.py
```

The program requires NumPy, pandas, and SciPy and writes its results under the example's `results/` directory. Inspect its inputs and verification assertions before running it. The two endpoints are weights one and 2/7; retain the intermediate scenarios when examining the direction of change. If code execution is unavailable, label the numerical assessment as an inspection of saved output.

Use this prompt:

> Explain the manager's decision, observation unit, synthetic population weights, effect units, prior, and flagging rule before interpreting the output. Construct a table of average MSE, harmed-group MSE, detection among harmed groups, and false flags among unharmed groups. Reproduce the endpoint values from the supplied code. Distinguish a calculation you executed from one you inspected. Derive the raw-signal cutoff under the posterior rule and explain why its nominal 95% level does not fix actual false flags.

Independently verify three claims: MSE falls from 1 to 2/7; detection falls from 63.88% to 14.07%; false flags fall from 5% to approximately 0.1045%. Explain why the last change is material to the evaluation. Check the 90%/10% population weights before interpreting average MSE. Write the multiplication that produces annual missed-case exposure and identify the additional premise needed to call it avoidable loss.

## Compare the Claims

Consider two hypothetical dashboard statements:

1. “The revised estimator lowers population-average MSE in the specified synthetic population.”
2. “The revised estimator produces fewer flags, demonstrating that the retailer's pricing is harmless.”

Use this prompt:

> Assess each claim sentence by sentence. Identify the supported calculation, any change in the object being measured, and the missing premises. Explain how the second statement could benefit a seller whose harmful pricing continues. Use “juking the stats” as an institutional analogy from The Wire. Identify the additional evidence needed to infer intentional manipulation by any particular person or organization. Preserve the distinction between a method's mathematical properties and the conclusions someone draws from it.

Your assessment should identify where a detected-case count becomes a claim about underlying conduct. Give a hypothetical example of deliberate gaming and another of good-faith model use with an overstated conclusion. Explain what evidence would distinguish them.

## Require the Strongest Reply

Use a separate LLM pass:

> Defend partial pooling and conservative detection as strongly as the supplied evidence permits. Explain the benefits of fewer false flags, prior information, and better average estimation. Then examine the matched-5%-false-flag calculation. Does positive shrinkage destroy information in this example? Explain what would be needed to evaluate an actual hierarchical model with estimated hyperparameters. Identify any claim in the critique that this reply defeats or narrows.

Verify that detection becomes 63.88% for both endpoints after matching actual false flags. A response claiming inherent information loss from this known positive rescaling is incorrect. Report the narrowed criticism: the nominal posterior rule and its institutional interpretation create the demonstrated problem. Do not generalize the numerical result to every heterogeneity specification or to a named researcher's intentions.

## Design a Rule That Can Be Justified

Use this final prompt:

> Propose a reporting rule with distinct categories for flagged concern, supported small burden relative to an explicit threshold, and unresolved burden. Preserve excluded cases and record the population and horizon. Compare the reasons of a seriously exposed customer, a falsely accused seller or employee, and an investigator with limited resources. Assess a feasible reversible inquiry against waiting. Explain why average MSE alone does not justify either policy. State which new evidence would change your recommendation.

Produce a one-page decision memo and attach the numerical table, source ledger, and corrected LLM output. The memo should state the claim, the statistical result, the strongest reply, the affected persons' objections, and the proposed action. Retain uncertainty that changes the action. An accusation of cheating requires evidence beyond the numerical comparison.

## Connect the Exercise to the Conference-Call Analysis

Choose one pricing statement from the existing call corpus. Preserve its original wording, speaker, audience, question, period, and contradictory passages. Compare coding it as “management describes restraint” with coding it as “customers experienced no harm.” Identify the evidence needed for the second code. Consult the [interview comparison](../../01_Resources/42_Qualitative_Evidence/PRICE_SETTING_INTERVIEWS.md) before proposing a cross-audience match. A change in a coded series can reflect the production of the record, even when the underlying pricing behavior has not changed.

## Information and the Model's Boundaries

For an optional ten-minute extension, consider a hypothetical renewal dashboard containing notice-display status, continued subscription, and revenue. Management treats the first two fields as evidence that customers understood and endorsed the terms. No comprehension measure, assistance request, or cancellation history is available.

Use this prompt:

> Identify what each field records and the premises required to interpret it as informed endorsement. Assess whether additional computation on the same fields resolves the missing information. Propose a small, relevant extension to the evidence and explain how it could change the recommendation. Compare disclosure alone with intelligible terms, timely help, effective refusal, and voluntary delegation. Give the strongest defense of disclosure and the strongest objection to your alternative. Do not assume either universal customer incompetence or universal informed choice.

Write two versions of the recommendation: one restricted to the available records, and one conditional on the additional evidence. Identify who bears the work and cost of using the information under each policy. Explain how a verified calculation could still support an unjustified conclusion if the represented object is too narrow. Link this explanation to the supplied p. 47 discussion of spreadsheets (Muller, 2018) and to M1 §1.24.1, M2 §2.33.6, and M9 §9.1.2. Attribute the Levy quotation to its appearance in the book unless you independently inspect the original source.

## Choosing Whether and How to Measure

For an optional 15–20-minute extension, compare two hypothetical uses of a weekly complaint-closure rate: a team diagnoses service delays, or management determines bonuses from the rate. No outcome data are supplied. Use the ten-item [measurement-use checklist](../../01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md#decide-whether-and-how-to-measure), adapted from the supplied chapter 16 pages (Muller, 2018, pp. 177–183). Save the source version, model name, date, prompts, and corrections alongside your response.

First ask your LLM:

> Define the managerial decision, complaint population, time window, numerator, denominator, and meaning of closure. Compare diagnosis with bonus determination using the same measure. Apply each of the ten checklist items, identifying its source page and the course application separately. For each proposed mechanism, state the observation that would help distinguish it from improved service. Assess proxy usefulness, marginal information, collection and opportunity costs, alternatives to standardized measurement, management's purpose, practitioner and customer participation, goal diversion, and the limits of transparency. Label unknown quantities and hypothetical examples. Give concise reasons grounded in the supplied sources; invent no data, quotation, or finding of misconduct.

Then give a fresh LLM session your draft and the same source guide:

> Challenge this recommendation. Give the strongest case for standardized measurement and external accountability, including the risks of unreviewable discretion. Identify who benefits and who bears the burden under each feasible alternative. Ask whether the recommendation has mistaken fewer recorded complaints for fewer underlying problems. Check whether proposed safeguards create new burdens or incentives. Explain what additional evidence could reverse the recommendation. Do not treat disagreement, participation, or a numerical score as sufficient ethical justification.

Prepare a short decision memo choosing to retain, simplify, change the use of, or discontinue the measure. Include:

1. The decision the information supports and what would be lost without it.
2. A record of expected benefits, burdens, and uncertainty, including work displaced by collection.
3. One practitioner and one customer objection, the strongest competing reasons, and a feasible response to each.
4. A named organizational role responsible for investigating discrepancies, correcting records, and reconsidering the measure.
5. A review trigger and the evidence that would change the decision. Explain what publication alone leaves unresolved.

Verify every source locator and challenge at least one suggestion from each LLM. State whether it changed your judgment and why. Treat the model's output as a proposal requiring assessment. The earlier fixed-signal pooling calculation concerns how a reporting rule treats given evidence; a new bonus policy could also change which evidence is produced. A causal claim about that response needs a suitable design and data. This extension supplies neither a field result nor a new graded requirement.

## Model Constructs and Institutional Authority

For an optional ten-minute extension, use the [source discussion](../../01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md#juking-the-rigor-model-constructs-and-institutional-authority) and M9 §9.57.9. Consider this hypothetical statement: “Our preferences are modeling approximations. The model predicts higher average consumer surplus, so complaints about personalized pricing require no further investigation.” No empirical estimates or customer records accompany it.

If the book pages are inaccessible, identify the course guide as the source of the paraphrase and mark primary-page verification as pending. Check the linked public author-summary extract for the narrower claims it supports. Preserve these access limits in the LLM's response and your memo.

Give your LLM this prompt:

> Separate the statement's model definition, conditional result, empirical interpretation, and institutional decision. Identify the premise needed for each transition and whether it is supplied. Explain what the abstraction disclaimer limits and what authority the conclusion nevertheless assigns to the model. Distinguish the philosophical position examined on Azzouni's pp. 56–57 from his broader project and from this course application. Do not infer that model constructs or causal effects are fictitious merely because their representation is selective. Give the strongest defense of using the model, including its possible empirical validation and the costs of mistaken intervention. Identify what additional evidence or justification would change your assessment.

Produce a four-row table, one row for each transition from estimated preferences to welfare, from modeled welfare to actual outcomes, from an average to individual burdens, and from outcomes to permission. State the relevant object, available support, missing premise, and consequence for the proposed decision. Then compare the evidential demands placed on the firm's claim and the customer's complaint. Explain any asymmetry through the available evidence, error costs, and feasible alternatives.

Verify the LLM's source attributions and rewrite the hypothetical assurance with only the support actually supplied. Preserve the distinction between an unsupported conclusion and evidence of knowing misrepresentation. If you use the pooling example, include the actual false-flag change and the matched-calibration result. The philosophical analogy supplies no additional numerical finding.
