# Identification, Detection, and Consumer Protection

A consumer-protection office observes firms introducing a fee at different dates. It wants to detect an increase in customers' monthly payments and decide whether to investigate or protect customers while the effect remains uncertain. The synthetic panel separates the precision of an estimator, its target under heterogeneous effects, and the consequences of withholding action.

## Population and Estimand

There are four periods and three cohorts: Early adopts in period 1, Late in period 2, and Never remains untreated through period 3. Each treated cohort contains 25 markets. The default comparison cohort also contains 25 markets. A market-period outcome is its average monthly fee per customer, in USD. Independent Gaussian market-period errors have known standard deviation 10. Untreated means contain additive cohort and period effects. There is no anticipation or spillover.

The target is the equal-weight mean effect across five treated cohort-period cells. The group-time estimator averages five two-by-two comparisons, each using Never and the adopting cohort's last untreated period. A balanced-panel TWFE coefficient supplies a restricted comparison. All probabilities are calculated analytically from known sampling variances; no random sample or empirical estimate is presented.

## What Changes

| Scenario | Target | TWFE Mean | Group-Time Mean | TWFE Rejection | Group-Time Rejection |
| --- | ---: | ---: | ---: | ---: | ---: |
| Constant USD 6 effect in each treated cell | 6 | 6 | 6 | 78.2% | 70.5% |
| USD 15 effect in Early's last two periods; zero elsewhere | 6 | 0 | 6 | 5.0% | 70.5% |

Rejection refers to a two-sided five-percent zero-null test with known variance. The first comparison demonstrates a precision cost for this particular group-time estimator, which permits heterogeneous effects and uses each cohort’s last untreated baseline. Other unbiased weighting schemes can use more untreated information. In the second, TWFE puts zero weight on the cells containing harm and no longer estimates the target. Its narrow interval cannot repair that mismatch. Both cases remain in the outputs because the conditions determine the interpretation.

Reducing the Never cohort from 25 to 5 markets lowers group-time power against USD 6 from 70.5% to 30.3%. Increasing it to 100 raises power to 88.5%. These are changes in available comparison information, not a theorem ranking old and new methods. A separate scalar pre-trend example holds a USD 2 violation fixed and varies its standard error from 1 to 3. Noisy evidence more often passes a zero-pre-trend test.

## Reproduction

```sh
python3 03_Data_and_Code/Identification_and_Protection/did_power.py
python3 03_Data_and_Code/Identification_and_Protection/verify_did_power.py
```

Only Python 3's standard library is required. Paths resolve relative to the program. `results/` contains population cell means, exact estimator weights, estimator comparisons, comparison-count sensitivity, pre-trend probabilities, the power curve, and a JSON summary. The independent checks cover nuisance cancellation, target weights, separately calculated variances, null rejection size, a normal-probability benchmark, and the delayed-harm counterexample.

The program implements an elementary unconditional group-time comparison. It does not reproduce a full software package, bootstrap, unknown-variance cluster correction, or real data-center panel. The [reading guide](../../01_Resources/55_Identification_and_Consumer_Protection/README.md) distinguishes the methodological sources, the synthetic construction, and the philosophical application. Complete Python appears in [M6 §6.53](../../06_Lecture_Notes/modules/M06_Causal_Inference_and_Experiments.md#653-staggered-adoption-and-the-information-available-for-detection); [M9 §9.86](../../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md#986-identification-as-a-condition-for-consumer-protection) develops the argument about protection.
