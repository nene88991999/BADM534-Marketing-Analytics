# Causal Evidence and Joint Requirements

A firm comparing policies needs to know whether one feasible policy meets all required protections. A regulator examining an average treatment effect may also need to know how many people the intervention harms. The synthetic constructions compare separate protection screens, marginal potential outcomes, and complete hard-intervention laws. They show why valid summaries can leave joint questions unresolved.

## Inputs and Comparisons

The first construction contains three equally weighted policies and three stipulated binary screens: clear prices, effective refusal, and refund access. A policy qualifies only when all screens pass. Each screen passes for two policies, while the joint passing set is empty. The denominator is three policies throughout. The screens illustrate a stated design commitment; their substantive adequacy requires a separate argument.

The second construction contains two alternative populations of 100 people. Binary potential outcomes record success without and with a policy. Both populations have untreated success .20, treated success .40, and average effect .20. Their shares harmed are 0 and .20. These are exact population inputs, with no sampling error, estimation, fitted model, or claim to reproduce a published study. Random assignment with one observed outcome per person could identify the marginal distributions under its conditions; it would not reveal the pairing of both potential outcomes for each person.

## Run and Outputs

Python 3 and its standard library suffice. From this folder, run:

```sh
python3 causal_evidence_and_unity.py
```

| Output | Unit and Meaning |
| --- | --- |
| [policy_screens.csv](outputs/policy_screens.csv) | One row per synthetic policy, with binary screen outcomes and their conjunction. |
| [joint_outcome_counts.csv](outputs/joint_outcome_counts.csv) | People in each joint potential-outcome cell, separately for each world. |
| [outcome_summaries.csv](outputs/outcome_summaries.csv) | Marginal success shares, average effect, harm share, and benefit share in each world. |
| [summary.json](outputs/summary.json) | Denominators, bounds, synthetic status, and scope. |

The program expands the joint counts into individual pairs and independently calculates the margins, mean effect, harm share, and benefit share. It checks that the net benefit share equals the average effect. No random seed is needed because the examples enumerate exact counts.

## Provenance and Interpretation

These are original course illustrations. The common-witness distinction is elementary predicate logic. The probability bounds follow from intersections and complements. The philosophical connection is an application of the distinction between constituents and unity, with no inference that DiD is invalid or that causal relations do not exist (Betti, 2015, *Against Facts*, chs. 2–3, [publisher](https://mitpress.mit.edu/9780262029216/against-facts/)).

See [M6 §6.58](../../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md#658-average-effects-and-joint-counterfactual-outcomes), [M9 §9.89](../../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md#989-causal-truths-and-the-unity-of-an-explanation), and the [critical reading](../../01_Resources/55_Identification_and_Consumer_Protection/MIXTAPE_REVIEW.md). These public examples contain no private research notes or source manuscripts.

## Verification

Execution and exact-count checks passed on December 5, 2026. An additional enumeration of every feasible binary joint table with these margins confirmed that the harm share ranges from 0 to .20 in increments of .01 for populations of 100. Enumeration of the eight binary screen patterns confirmed the intersection bounds at marginal passing shares of two thirds. These calculations establish the logical examples; they do not measure textbook effects or household electricity impacts.

## Philosophical Interpretation

M9 §9.90.5 connects these constructions to the authority claimed for causal results. The common-witness example establishes a logical gap; the joint-outcome example establishes non-identification under the specified information. Neither calculation measures the prevalence or social effects of a research practice. The [argument exercise](../../07_Labs/Philosophical_Arguments/CAUSAL_AUTHORITY.md) asks which further premises support a unified explanation or a justified action.

## All Hard Interventions and Individual Harm

A third construction compares a new service policy with existing service for equally weighted eligible customers. Success means resolution within 30 days. Two independent fair binary latent variables determine assignment and response; the four latent states each have mass one quarter. Model A leaves every person's outcome unchanged. Model B reverses it. Both models have success probability one half under each policy and average effect zero. Their harmed shares are zero and one half.

Run `python3 hard_interventions.py` from this folder using Python 3 and its standard library. No installation, data download, seed, or fitted model is required. Run `python3 verify_hard_interventions.py` to compare the saved results with analytic probabilities and independently enumerate feasible joint count tables. The program enumerates the complete joint distribution of policy and outcome under nine settings: each variable can follow its equation or be fixed to zero or one. Fixing an outcome is a mathematical intervention and need not be a feasible service action. All probabilities are exact fractions.

| Output | Unit and Meaning |
| --- | --- |
| [hard_intervention_laws.csv](outputs/hard_intervention_laws.csv) | 72 rows: two models, nine hard-intervention settings, four joint cells. `natural` means the equation remains active. |
| [hard_intervention_counterfactuals.csv](outputs/hard_intervention_counterfactuals.csv) | Eight rows: four potential-outcome cells for each model, holding latent state fixed across policies. |
| [hard_intervention_summaries.csv](outputs/hard_intervention_summaries.csv) | Two rows: success margins, average effect, helped share, and harmed share. |
| [hard_intervention_summary.json](outputs/hard_intervention_summary.json) | Synthetic status, latent weights, intervention scope, and exact harmed-share bounds. |

This example adapts the fair-noise construction in (Bareinboim et al., 2022, Example 27.6) and (Emadi, 2026, version 2). The [source guide](../../01_Resources/55_Identification_and_Consumer_Protection/CAUSAL_DESCRIPTION_GAP.md) records primary links and assumptions. Model B has full observational support and violates faithfulness. Neither minimal-graph knowledge nor faithfulness is imposed. Mixtures of the mechanisms preserve all intervention laws and attain intermediate harmed shares between zero and one half. The two pure models attain the endpoints. Compatibility of the models assigns neither a probability.

The complete program is printed in [M6 §6.58.2](../../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md#6582-all-hard-interventions-can-leave-individual-harm-unresolved). [Verification](VERIFICATION.md) records execution and independent checks. The [optional practice](../../07_Labs/Evidence_Standards/COUNTERFACTUAL_HARM.md) connects the unresolved information to a defended policy rule.
