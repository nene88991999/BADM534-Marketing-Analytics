# Causal Evidence and Joint Requirements

A firm comparing policies needs to know whether one feasible policy meets all required protections. A regulator examining an average treatment effect may also need to know how many people the intervention harms. These two synthetic constructions show why separate valid summaries can leave those questions unresolved.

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
