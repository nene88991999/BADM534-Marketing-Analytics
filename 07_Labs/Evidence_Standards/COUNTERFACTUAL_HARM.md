# Exact Average Effects and Unresolved Individual Harm

This optional, ungraded 25-minute exercise considers a service policy for eligible customers with an unresolved request. Each customer has equal population weight. The outcome is successful resolution within 30 days, coded one; zero denotes failure. The construction stipulates that success is beneficial. All probabilities are synthetic and exact.

Read [M6 §§6.58.2–6.58.3](../../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md#6582-all-hard-interventions-can-leave-individual-harm-unresolved) and [M9 §9.91](../../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md#991-individual-harm-and-reasons-for-action). Run commands and outputs are in the [example folder](../../03_Data_and_Code/Causal_Evidence_and_Unity/README.md#all-hard-interventions-and-individual-harm).

## Define the Decision and Predict the Result: 5 Minutes

Compare retaining the existing service with introducing the new policy. In Model A, the policy changes no customer's outcome. In Model B, it reverses every customer's outcome. Half the population would succeed under the existing service in either model. Before calculating, predict the average effect, share helped, and share harmed in each model. Identify which quantities require knowing two outcomes for the same person.

## Inspect the Complete Intervention Comparison: 8 Minutes

From the example folder, run:

```sh
python3 hard_interventions.py
```

Inspect `outputs/hard_intervention_laws.csv`. Its 72 rows cover two models, nine settings, and four joint policy-outcome cells. Confirm that probabilities sum to one within each model and setting. Match the four-cell distributions between models, including settings that fix the outcome. Explain why that formal operation need not be a feasible service policy.

Inspect `outputs/hard_intervention_counterfactuals.csv` and `outputs/hard_intervention_summaries.csv`. Explain how identical intervention distributions can coexist with different joint counterfactual distributions. Identify the information supplied by holding a latent customer state fixed across policies. Would recruiting more independent customers under the same interventions supply it?

## Examine an Additional Assumption: 5 Minutes

Suppose the new policy cannot turn any customer's success into failure. State this monotonicity restriction in terms of the two potential outcomes. Combine it with the exact zero average effect. Determine which model survives and whether randomization established the restriction. Consider what subject-matter evidence could support it and what a stable repeated-customer design would need to assume.

## Defend a Rule and Answer an Objection: 7 Minutes

Compare immediate rollout, retaining the existing service, and a feasible reversible trial with monitoring and access to a remedy. State the implementation costs and information requirements your recommendation needs. Distinguish a firm maximizing expected resolutions from a principle concerned with severe personal burdens. Explain whose objection could reasonably defeat the proposed rule, including an objection to delaying access to a beneficial policy. Compatibility of the two models assigns neither of them a probability.

Present a recommendation, its empirical premises, its normative premise, the strongest objection, and a condition for revision. A possible harm is relevant to scrutiny without automatically settling the decision. Choosing a rule requires considering available alternatives and the reasons of the people who would bear their costs.

## Public Calculation Checks

Both success margins are one half and both average effects are zero. Model A helps and harms nobody. Model B helps one half and harms one half. The harmed-share bounds are zero and one half. Monotonicity combined with zero average effect implies that everyone has zero effect in this binary setup. The program verifies equality of all nine hard-intervention laws using exact fractions. These are mathematical checks for the exercise; they provide no observed harm rate in an actual service population.

The construction is adapted from [(Bareinboim et al., 2022)](https://ftp.cs.ucla.edu/pub/stat_ser/bareinboim-etal-ch27-acm-2021.pdf) and [(Emadi, 2026, version 2)](https://arxiv.org/abs/2605.02177v2). The discussion of reasons applies [(Scanlon, 1998, ch. 5)](https://e-edu.nbu.bg/pluginfile.php/314831/mod_resource/content/0/scanlon_5.1-3.pdf). The [reading guide](../../01_Resources/55_Identification_and_Consumer_Protection/CAUSAL_DESCRIPTION_GAP.md) states the source scopes and limits.
