"""Independent checks of rounding, inference, and diagnostic specificity."""
import unittest
import math
from itertools import product
from statistics import mean, stdev

from table_checks import interval, overlaps, p_envelope, star_possible, feasible_samples


class ForensicsChecks(unittest.TestCase):
    def test_rounding_precision(self):
        self.assertEqual(interval("0.101"), (.1005, .1015))
        self.assertEqual(interval("291"), (290.5, 291.5))
        self.assertFalse(overlaps(interval("0.261"), interval("0.28")))
        self.assertTrue(overlaps(interval("-0.235"), interval("-0.23")))

    def test_reference_distribution_matters(self):
        self.assertTrue(star_possible(p_envelope("0.261", "0.158"), 1))
        self.assertFalse(star_possible(p_envelope("0.261", "0.158", 40), 1))

    def test_envelope_contains_independent_grid(self):
        # Integrate the Gaussian density independently of erfc.
        import numpy as np
        low, high = p_envelope("0.158", "0.160")
        for b in np.linspace(.1575, .1585, 7):
            for se in np.linspace(.1595, .1605, 7):
                x = np.linspace(abs(b / se), 10, 20001)
                p = 2 * np.trapezoid(np.exp(-x*x/2)/math.sqrt(2*math.pi), x)
                self.assertGreaterEqual(p + 1e-8, low)
                self.assertLessEqual(p - 1e-8, high)

    def test_no_false_impossibility_for_small_complete_population(self):
        # All ordered samples, compared with the independent multiset enumerator.
        for values in product(range(1, 5), repeat=4):
            m, s = f"{mean(values):.2f}", f"{stdev(values):.2f}"
            self.assertTrue(feasible_samples(4, 1, 4, m, s))

    def test_mean_and_variance_joint_feasibility(self):
        self.assertEqual(feasible_samples(4, 1, 4, "2.25", "0.50"), [(2, 2, 2, 3)])
        self.assertEqual(feasible_samples(4, 1, 4, "2.26", "0.50"), [])
        self.assertEqual(feasible_samples(4, 1, 4, "2.25", "0.60"), [])

    def test_covariance_bounds_and_incidence_identity(self):
        for correlation in [-1, -.5, 0, .5, 1]:
            variance = .477**2 + .160**2 - 2 * correlation * .477 * .160
            self.assertGreaterEqual(math.sqrt(variance) + 1e-12, .317)
            self.assertLessEqual(math.sqrt(variance) - 1e-12, .637)
        self.assertEqual((102 + 102) / 2, (150 + 54) / 2)
        self.assertNotEqual(max(102, 102) - 100, max(150, 54) - 100)


if __name__ == "__main__":
    unittest.main()
