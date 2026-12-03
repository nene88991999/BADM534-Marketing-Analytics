"""Independent probability, optimization, transformation, and unit checks."""
import math
import unittest

from electricity_study_scaling import doubling_percent
from pvalue_calibration import calibration


class EvidenceCalibrationTests(unittest.TestCase):
    def test_known_reference(self):
        result = calibration(0.05, 0.5)
        self.assertAlmostEqual(result["bf10_upper"], 2.4560234866, places=8)
        self.assertAlmostEqual(result["posterior_nonzero_upper"], 0.7106501145, places=8)

    def test_prior_odds_update(self):
        for q in [0.01, 0.2, 0.5, 0.9, 0.99]:
            row = calibration(0.03, q)
            odds = q / (1 - q) * row["bf10_upper"]
            self.assertAlmostEqual(row["posterior_nonzero_upper"], odds / (1 + odds))

    def test_maximum_against_grid(self):
        for p in [0.001, 0.01, 0.05, 0.1]:
            row = calibration(p, 0.5)
            grid_max = max(calibration(p, i / 10000)["increase_upper_pp"]
                           for i in range(10001))
            self.assertLess(abs(grid_max - row["max_increase_pp"]), 1e-5)
            best = calibration(p, row["maximizing_prior"])
            self.assertAlmostEqual(best["increase_upper_pp"], row["max_increase_pp"])

    def test_domain_and_endpoints(self):
        for p in [0, -0.1, 1 / math.e, 1, math.nan, math.inf]:
            with self.assertRaises(ValueError):
                calibration(p, 0.5)
        for q in [-0.1, 1.1, math.nan, math.inf]:
            with self.assertRaises(ValueError):
                calibration(0.05, q)
        for q in [0, 1]:
            self.assertEqual(calibration(0.05, q)["posterior_nonzero_upper"], q)

    def test_prior_sensitivity_and_limit(self):
        self.assertGreater(calibration(0.05, 0.9)["posterior_nonzero_upper"], 0.95)
        near_boundary = calibration((1 - 1e-8) / math.e, 0.2)
        self.assertAlmostEqual(near_boundary["posterior_nonzero_upper"], 0.2)

    def test_density_bound_attainable_at_fixed_p(self):
        # P~Beta(a,1) gives Y~Exponential(a); maximize its density at fixed p.
        p = 0.05
        a = -1 / math.log(p)
        bf = a * p ** (a - 1)
        self.assertAlmostEqual(bf, calibration(p, 0.5)["bf10_upper"])

    def test_ihs_change_matches_direct_levels(self):
        k, beta = 1.0, -0.035
        transform = lambda x: math.log(x + math.sqrt(x * x + 1))
        ratio = math.exp(beta * transform(2 * k)) / math.exp(beta * transform(k))
        self.assertAlmostEqual(doubling_percent(beta, k), 100 * (ratio - 1))

    def test_large_capacity_and_invalid_inputs(self):
        self.assertAlmostEqual(doubling_percent(-0.035, 100000),
                               100 * (2 ** -0.035 - 1), places=8)
        for k in [0, -1, math.nan, math.inf]:
            with self.assertRaises(ValueError):
                doubling_percent(-0.035, k)


if __name__ == "__main__":
    unittest.main()
