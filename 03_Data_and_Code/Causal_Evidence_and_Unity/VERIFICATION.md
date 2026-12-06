# Causal Information Verification

Checked December 5, 2026. The example contains synthetic population laws and exact calculations.

## Numerical Checks

`python3 hard_interventions.py` completed using Python 3 and the standard library. Exact fractions verify equality of the full policy-outcome distribution between models in all nine hard-intervention settings. The two counterfactual tables imply identical success margins and average effects, with harmed shares of zero and one half.

`python3 verify_hard_interventions.py` independently checked the saved tables without importing the structural-response functions. The analytic law assigns independent fair values to unfixed variables and point masses to fixed variables. All 72 cells, 18 normalized distributions, eight counterfactual cells, and two summaries matched. Enumeration of all feasible binary joint count tables for 100 equally weighted people with both success margins equal to 50 produced 51 tables. The harmed share ranges from zero to one half in increments of one hundredth. The monotone endpoint has no helped or harmed customers.

The table enumeration establishes the endpoints and the finite-population grid. Mixtures of the endpoint mechanisms preserve every intervention law and supply intermediate harmed shares. Compatibility of those mechanisms assigns no prior probability to them.

## Reproduction

From this folder, run:

```sh
python3 hard_interventions.py
python3 verify_hard_interventions.py
```

From the repository root, run `python3 scripts/check_lecture_code.py`. The full example listing in M6 §6.58.2 matches the standalone script. The course-wide checker verified 163 matching, syntactically valid source blocks. The existing lecture-example verifier also completed.

## Scope

The construction adapts the fair-noise example in (Bareinboim et al., 2022, Example 27.6) and (Emadi, 2026, version 2); primary links and source inspection scopes are in the [reading guide](../../01_Resources/55_Identification_and_Consumer_Protection/CAUSAL_DESCRIPTION_GAP.md). No empirical treatment effect, harmed share, electricity-price model, or AI benchmark was estimated. The philosophical discussion concerns the additional premises needed for action and claims no mathematical proof of a moral conclusion.

## Documents and Publication Files

The complete notes and Marketing Dialectics were rebuilt with Pandoc and Tectonic, yielding 867 and 285 PDF pages. Sessions 2, 10, 11, and 14 were rebuilt with complete Markdown companions. The combined lecture PDF retains 675 slides, with 45 slides and 170 scheduled minutes per meeting. Existing artwork and analytical figures were preserved.

Visual inspection covered 42 rendered pages: 22 note pages including neighboring material, 11 student-slide pages, and nine presenter panels. Concise presenter summaries prevent overflow while full explanations remain in companions. Final note builds and all four presenter builds reported no overfull boxes, missing characters, or compilation errors. Existing underfull-box and package warnings remain.

The slide checker verified timing, publication files, companions, and page counts. Local links in changed Markdown files resolved, and both resource catalogs retained unique IDs. Source versions and inspection scopes are recorded in collection 55 entries I17–I23. The reading and exercise add no graded requirement, course meeting, or empirical result.
