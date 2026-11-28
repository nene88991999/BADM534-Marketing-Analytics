"""Independent checks of weights, variance, power, and retained counterexamples."""

from fractions import Fraction
from math import isclose, sqrt
from did_power import (CELLS, GROUPS, PERIODS, TREATED, distribution,
                       group_time_weights, rejection_probability, twfe_weights)


def main():
    direct = {("Early", 0): Fraction(-3, 5), ("Early", 1): Fraction(1, 5),
              ("Early", 2): Fraction(1, 5), ("Early", 3): Fraction(1, 5),
              ("Late", 0): Fraction(0), ("Late", 1): Fraction(-2, 5),
              ("Late", 2): Fraction(1, 5), ("Late", 3): Fraction(1, 5),
              ("Never", 0): Fraction(3, 5), ("Never", 1): Fraction(1, 5),
              ("Never", 2): Fraction(-2, 5), ("Never", 3): Fraction(-2, 5)}
    assert group_time_weights() == direct
    for weights in (direct, twfe_weights()):
        assert all(sum(weights[g, t] for t in PERIODS) == 0 for g in GROUPS)
        assert all(sum(weights[g, t] for g in GROUPS) == 0 for t in PERIODS)
        assert sum(weights[c] for c in TREATED) == 1
        assert isclose(distribution(weights, dict.fromkeys(TREATED, 6))[0], 6)
    # Independent sums of squared coefficients for known cell-mean variance 4.
    assert isclose(distribution(direct, {})[1], 2.4)
    assert isclose(distribution(twfe_weights(), {})[1], sqrt(4.8))
    # Exact null size and symmetry; published textbook z-table benchmark.
    assert isclose(rejection_probability(0, 2), 0.05, abs_tol=1e-12)
    assert isclose(rejection_probability(6, 2.4), 0.705418001, abs_tol=1e-8)
    assert isclose(rejection_probability(-6, 2.4), rejection_probability(6, 2.4))
    # Delayed effects contribute to the target while receiving zero TWFE weight.
    delayed = {("Early", 2): 15, ("Early", 3): 15}
    assert distribution(direct, delayed)[0] == 6
    assert distribution(twfe_weights(), delayed)[0] == 0
    assert isclose(distribution(direct, {}, never_markets=5)[1] ** 2, 17.28)
    # Directly apply weights to levels with arbitrary group and period shifts.
    means = {c: 40 + 7 * GROUPS.index(c[0]) + 3 * c[1] + delayed.get(c, 0) for c in CELLS}
    assert sum(direct[c] * means[c] for c in CELLS) == 6
    print("Passed: exact cell weights, nuisance cancellation, target, independent variances, null size, normal power, and delayed-harm counterexample.")


if __name__ == "__main__":
    main()
