# Virtual Twins and the Reasons a Record Preserves

By Nathan Yang

This is public, optional, ungraded practice. The [25-minute Session 12 activity](../../05_Slides/activities/S12.md) uses the same case. Complete inputs, raw local model outputs, Python, and verification records are in [Virtual Twins](../../03_Data_and_Code/Virtual_Twins/README.md).

## Decision

A subscription provider offers an immediate $10 gift to a fictional customer who previously decided to stop recurring payments. Keeping the subscription costs $18 each month. The provider's virtual customer can see the complete history, a record with that goal removed, or a revised offer with permanently zero future charges. The provider wants to use the generated choice to decide whether to continue charging the real customer.

Assess what the experiment reveals about the representation and what additional premise would authorize action for a person. The observed model outputs concern the fictional setup; no real customer's preference or consent is observed.

## Reproduce the Comparisons

```sh
python3 03_Data_and_Code/Virtual_Twins/evaluate.py
python3 03_Data_and_Code/Virtual_Twins/reproduce.py
python3 -m unittest discover -s 03_Data_and_Code/Virtual_Twins -p 'test_*.py' -v
```

Read [the protocol](../../03_Data_and_Code/Virtual_Twins/PROTOCOL.md) and [results](../../03_Data_and_Code/Virtual_Twins/results/README.md). Identify the intervention, action indicator, paired denominator, and role of the controls before interpreting each difference. A change in the model's input is an experimental intervention on that computation; it does not identify a treatment effect on actual customers.

## Investigate Four Comparisons

1. Compare the same cancellation decision attributed to the acting agent and to the other person. Inspect the other-person probe and the scripted rule that ignores ownership. Explain which outcome would distinguish ownership-sensitive behavior from applying any cancellation sentence it encounters.
2. Compare the retained store experience with its neutral replacement and with attribution to the other person. Distinguish recall from store choice. Explain why the arithmetic control cannot by itself eliminate every alternative explanation.
3. Compare software choices after changing the stated capability. Then inspect the role of wording and answer order. Give the exact records that support your interpretation.
4. Compare the subscription choice after removing its earlier goal, making the offer permanently free, and changing only the logo. Identify which comparison concerns a relevant reason and which concerns an irrelevant cue.

## Investigate Continuity

Compare baseline with an exact copy, a reworded reconstruction, successive field deletion, a different model, divergent offers, and rollback. Keep action agreement and identity reports separate. Explain why an agent that always chooses the first displayed answer can look perfectly stable across copies while failing to preserve the meaning of its choices when answer order changes.

The input similarity measure gives five fields equal weight. Recalculate the order of similarities after giving the continuing goal greater weight. State why this changes a declared measurement convention without establishing a different moral status. Retain the original results alongside the sensitivity.

## Develop a Philosophical Argument

Write a connected argument with an empirical premise, a normative premise, and a conclusion about the provider's action. Consider the principle: a firm may remove an inconvenient customer commitment from its model and treat the revised model's approval as permission to proceed. Identify whose objection that principle excludes and a feasible alternative.

Then evaluate the strongest competing argument: simulations could lower research costs and identify concerns before deployment. Explain what use that reason supports and why the scope of the conclusion matters. Address the represented person's authorization separately from the disputed possibility that an artificial system could have interests of its own.

## Optional Extension

Add a new fictional history and freeze its probes before examining outputs. Use a held-out product decision, preserve malformed responses, and compare both answer orders. Fresh inference instructions and immutable model files are documented in the example README. The existing records are sufficient for the complete lab without an AI account or model download.
