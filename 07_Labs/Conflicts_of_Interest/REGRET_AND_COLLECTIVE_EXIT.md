# Regret, Revenue, and Collective Exit

Optional ungraded practice, approximately 25 minutes. Read the [source guide](../../01_Resources/49_Online_Engagement_and_Agency/REGRET_AND_COLLECTIVE_EXIT.md), M8 §§8.2.4–8.2.5, and M9 §§9.46.1–9.46.2. This exercise adds no submission requirement or permission to experiment on people.

## A Feed-Design Decision

A hypothetical platform is considering effective stopping controls, optional uninterrupted viewing, and a way for groups to coordinate reduced use while preserving access to essential messages. Management proposes ranking these designs by advertising revenue. A consumer advocate proposes ranking them by next-day regret. Your task is to assess the evidence and defend a governing principle that addresses the affected people's reasons.

## Assess the Claims: Five Minutes

Classify each proposition as descriptive evidence, experimental evidence, a model-dependent counterfactual, or a normative premise. Identify its population, horizon, and missing inferential step where relevant.

1. People who report using an activity also report regretting it.
2. A video-switching manipulation increases boredom in a particular task.
3. Eliminating self-control problems in an estimated model reduces predicted steady-state use.
4. Willingness to pay for conditional collective deactivation establishes the welfare effect of a worldwide ban.
5. A platform ought to honor an informed stopping instruction.

Use the original references to correct proposition 4. Explain whether the three empirical mechanisms in propositions 1–3 support the same product change. State one observation that would challenge your preferred interpretation.

## Reproduce the Counterexample: Seven Minutes

Run from the repository root:

```bash
python3 03_Data_and_Code/Conflicts_of_Interest/regret_revenue.py
```

For the synthetic 100-minute block, category A occupies 31 minutes. Compute its gross-revenue share when its per-minute revenue is half, equal to, and twice that of category B. Then compare removing A when none, half, or all of its minutes are replaced by B under equal rates. Explain why allocation and intervention are different quantities. Identify what additional observations and behavioral conditions would be needed to apply the calculation to a real platform. The category label supplies no information about regret or diagnosis.

## Compare Reasons: Nine Minutes

Construct the strongest argument for honoring a user's chosen boundary and the strongest objection from a user who values extended access. Add the position of a person who cannot leave without losing contact with peers. Distinguish a self-control intervention from a change in the social outside option. Assess a creator's or worker's objection to the proposed design without assuming that all commercial losses have the same importance.

Explain which preference evidence has authority in your recommendation and why. A next-day regret report, a preselected limit, and an informed revision can conflict. Discuss how you would distinguish a deliberate revision from repeated pressure to override a limit. An LLM can help reconstruct the competing arguments; verify its citations and keep its normative assumptions explicit.

## Revise the Decision: Four Minutes

Give a brief recommendation with a factual premise, a normative premise, a feasible alternative, and a condition for revision. Specify separate commercial, experiential, and agency outcomes. Include follow-up among people who leave the platform, a plan for missing responses, and the unit of assignment if peers can affect one another. Identify which question remains unresolved rather than forcing all outcomes into an unsupported welfare score.
