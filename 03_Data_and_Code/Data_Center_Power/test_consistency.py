"""Independent feasibility and rounding checks, including passing counterexamples."""
import unittest
from decimal import Decimal as D

import numpy as np
from scipy.optimize import linprog
from scipy.stats import norm

import consistency as c


class ConsistencyTests(unittest.TestCase):
    def test_decimal_precision_and_negative_intervals(self):
        self.assertEqual(c.interval('0.010'), (D('.0095'), D('.0105')))
        self.assertEqual(c.interval('-0.23'), (D('-.235'), D('-.225')))
        self.assertEqual(c.interval('291'), (D('290.5'), D('291.5')))

    def test_capacity_contradiction_with_integer_arithmetic(self):
        # Units of 0.005 MW avoid floating point and independently encode rounding.
        least_large = 1061 * (4281 * 2 - 1)
        greatest_all = 1758 * (2574 * 2 + 1)
        self.assertEqual(D(least_large - greatest_all) / 200, D('156.395'))
        self.assertGreater(least_large, greatest_all)

    def test_partition_has_explicit_feasible_unrounded_means(self):
        # A concrete witness prevents treating the 3.07 MW discrepancy as an error.
        mean_cloud, mean_other = D('49.40'), D('36.83')
        mean_large = (505 * mean_cloud + 556 * mean_other) / 1061
        self.assertEqual(mean_large.quantize(D('.01')), D('42.81'))

    def test_median_bounds_against_independent_linear_programs(self):
        for n in (4, 5, 6, 9, 10):
            k = n // 2
            eq = np.zeros((3, n))
            eq[0, 0], eq[1, -1] = 1, 1
            if n % 2:
                eq[2, k] = 1
            else:
                eq[2, k-1:k+1] = .5
            order = np.zeros((n-1, n))
            for j in range(n-1):
                order[j, j], order[j, j+1] = 1, -1
            optimum = []
            for sign in (1, -1):
                fit = linprog(sign * np.ones(n)/n, A_ub=order, b_ub=np.zeros(n-1),
                              A_eq=eq, b_eq=[2, 19, 7], bounds=[(2, 19)]*n,
                              method='highs')
                self.assertTrue(fit.success)
                optimum.append(sign * fit.fun)
            np.testing.assert_allclose(c.median_mean_bounds(n, 2, 7, 19), optimum)

    def test_p_envelope_contains_dense_grid_including_zero_crossing(self):
        for coef in ('0.004', '-0.060', '0.000'):
            cb, sb = c.interval(coef), c.interval('0.002')
            low, high = c.p_bounds(cb, sb, norm)
            grid = 2 * norm.sf(np.abs(np.linspace(*map(float, cb), 101)[:, None]) /
                               np.linspace(*map(float, sb), 101)[None, :])
            self.assertGreaterEqual(grid.min() + 1e-14, low)
            self.assertLessEqual(grid.max() - 1e-14, high)

    def test_coarse_rounding_explains_single_star(self):
        # Both values display as .004 and .002, yet their two-sided p exceeds .05.
        b, s = .0036, .0020
        self.assertEqual(f'{b:.3f}', '0.004')
        p = 2 * norm.sf(b/s)
        self.assertGreater(p, .05)
        self.assertLess(p, .10)

    def test_combination_and_pvalue_have_joint_feasible_witness(self):
        # Rounded component sum, reported total, reported SE, and p all agree.
        terms = [1.3264, -.6746, -.3646, -.5206]
        beta, se = sum(terms), .2851
        self.assertEqual([f'{x:.3f}' for x in terms], ['1.326', '-0.675', '-0.365', '-0.521'])
        self.assertEqual(f'{beta:.2f}', '-0.23')
        self.assertEqual(f'{se:.2f}', '0.29')
        self.assertEqual(f'{2 * norm.sf(abs(beta/se)):.2f}', '0.41')

    def test_source_transcription_keys_and_counts(self):
        estimates = c.read_csv('reported_estimates.csv')
        stars = c.read_csv('reported_stars.csv')
        self.assertEqual(len(stars), 48)
        self.assertEqual({r['id'] for r in stars}, {r['id'] for r in estimates if r['column'] != 'prose'})
        capacities = {r['sample']: r for r in c.read_csv('capacity_summaries.csv')}
        self.assertEqual(int(capacities['cloud_above_10']['count']) +
                         int(capacities['third_party_above_10']['count']), 1061)


if __name__ == '__main__':
    unittest.main()
