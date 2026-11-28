# Verification

Verified November 28, 2026.

## Execution and Checks

Executed `did_power.py` and `verify_did_power.py` using Python 3's standard library. The independent checks passed for exact group-time weights, cancellation of cohort and period effects, treated-cell weight totals, separately calculated sampling variances, the five-percent null rejection rate, a normal-probability benchmark, symmetry, and the delayed-harm counterexample. The full program in M6 §6.53.4 matches its source file.

| Calculation | Verified Result |
| --- | --- |
| Constant USD 6 effect, 25 markets in each cohort | TWFE SE 2.19089 and power 0.781908; group-time SE 2.4 and power 0.705418 |
| USD 15 in Early's last two periods, zero elsewhere | Target 6; TWFE mean 0 and rejection 0.05; group-time mean 6 and rejection 0.705418 |
| Five Never markets, 25 in each treated cohort | Group-time variance 17.28; power 0.303055 at USD 6 |
| One hundred Never markets | Group-time power 0.885379 at USD 6 |
| True pre-trend difference USD 2; SE 1 versus 3 | Probabilities of passing the zero-null diagnostic: 0.483995 versus 0.897734 |

The curve reads the generated aggregate table directly. Both numerical effect paths remain in the public output. A precision comparison is meaningful only when its estimators address the stated target under defended assumptions.

## Scope

These are exact known-variance Gaussian calculations for an original synthetic design. No empirical panel, causal-software package, reference simulation, or unknown-variance cluster procedure was run. The single pre-trend diagnostic does not model joint pre/post selection. The program demonstrates possible mechanisms and their conditions; it does not estimate a textbook's societal consequences or the electricity paper's power.
