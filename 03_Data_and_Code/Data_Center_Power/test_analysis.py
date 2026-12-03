"""Independent numerical and design checks; no underlying utility data required."""
import csv
import math
import unittest

import numpy as np
from scipy.integrate import quad
from scipy.stats import norm

import analyze as a


class PowerAssessmentTests(unittest.TestCase):
    def test_power_against_density_integration(self):
        for delta, se, alpha in [(0, 1, .05), (1, 1.059, .05), (2, 1.059, .1), (-2, 1.059, .05)]:
            c = norm.isf(alpha / 2) * se
            density = lambda x: norm.pdf((x - delta) / se) / se
            direct = quad(density, -np.inf, -c)[0] + quad(density, c, np.inf)[0]
            self.assertAlmostEqual(a.zero_power(delta, se, alpha), direct, places=10)

    def test_exact_mde_inverts_power(self):
        for se in [.158, .477, 493]:
            for target in [.8, .9]:
                for alpha in [.05, .1, .0125]:
                    result = a.exact_mde(se, target, alpha)
                    self.assertAlmostEqual(a.zero_power(result, se, alpha), target, places=10)

    def test_units_and_symmetry(self):
        for delta in [.5, 2, 4]:
            self.assertAlmostEqual(a.zero_power(delta, 1.059), a.zero_power(-delta, 1.059))
            self.assertAlmostEqual(a.zero_power(delta, 1.059), a.zero_power(1000 * delta, 1059))
        self.assertAlmostEqual(a.exact_mde(493) / 493, a.exact_mde(.158) / .158)

    def test_margin_test_size_and_tost_geometry(self):
        for margin in [1, 2, 3]:
            self.assertAlmostEqual(a.harm_exclusion_power(margin, margin, 1.059), .05)
            for truth in [margin, -margin, 2 * margin]:
                self.assertLessEqual(a.equivalence_power(truth, margin, 1.059), .05 + 1e-12)
        self.assertEqual(a.equivalence_power(0, 1, 1.059), 0)

    def test_margin_probability_by_seeded_simulation(self):
        rng = np.random.default_rng(20261203)
        n, se, truth, margin = 1_000_000, 1.059, .5, 2
        draws = rng.normal(truth, se, n)
        cutoff = norm.isf(.05) * se
        for simulated, expected in [
            (np.mean(draws + cutoff < margin), a.harm_exclusion_power(truth, margin, se)),
            (np.mean((draws - cutoff > -margin) & (draws + cutoff < margin)), a.equivalence_power(truth, margin, se))]:
            mcse = math.sqrt(expected * (1 - expected) / n)
            self.assertLess(abs(simulated - expected), 5 * mcse)

    def test_information_requirement(self):
        for margin, truth in [(1, 0), (2, 0), (2, 1)]:
            required_se = (margin - truth) / (norm.isf(.05) + norm.ppf(.8))
            self.assertAlmostEqual(a.harm_exclusion_power(truth, margin, required_se), .8)

    def test_selection_against_quadrature(self):
        for effect in [.5, 1, 3]:
            se, alpha = 1.059, .05
            c = norm.isf(alpha / 2) * se
            density = lambda x: norm.pdf((x - effect) / se) / se
            probability = quad(density, -np.inf, -c)[0] + quad(density, c, np.inf)[0]
            moment = quad(lambda x: abs(x) * density(x), -np.inf, -c)[0] + quad(lambda x: abs(x) * density(x), c, np.inf)[0]
            result = a.selection_metrics(effect, se, alpha)
            self.assertAlmostEqual(result['type_m_given_significance'], moment / effect / probability, places=9)
            self.assertAlmostEqual(result['type_s_given_significance'], quad(density, -np.inf, -c)[0] / probability, places=9)

    def test_contrast_matrix_and_endpoints(self):
        for rho in [-1, -.5, 0, .5, 1]:
            matrix = np.array([[.477**2, rho * .477 * .160], [rho * .477 * .160, .160**2]])
            contrast = np.array([1, -1])
            self.assertAlmostEqual(a.contrast_se(.477, .160, rho)**2, contrast @ matrix @ contrast)
        self.assertAlmostEqual(a.contrast_se(.477, .160, 1), .317)
        self.assertAlmostEqual(a.contrast_se(.477, .160, -1), .637)

    def test_donor_bounds_on_random_simplex(self):
        rng = np.random.default_rng(56)
        for n in range(2, 14):
            for _ in range(100):
                weights = rng.dirichlet(np.ones(n))
                low, high = a.donor_bounds(n, max(weights))
                self.assertLessEqual(low - 1e-12, weights @ weights)
                self.assertGreaterEqual(high + 1e-12, weights @ weights)

    def test_donor_sharp_equal_tail_construction(self):
        low, high = a.donor_bounds(4, .666)
        weights = np.array([.666, .334 / 3, .334 / 3, .334 / 3])
        self.assertAlmostEqual(weights @ weights, low)
        self.assertAlmostEqual(high, .666**2 + .334**2)

    def test_initial_stock_absorption(self):
        result = a.fixed_effect_illustration()
        self.assertAlmostEqual(result['slope_original'], .5, places=11)
        self.assertAlmostEqual(result['slope_changed_entry_effects'], .5, places=11)
        self.assertLess(result['max_residual_initial_stock'], 1e-12)
        self.assertLess(result['max_residual_difference_stock_vs_additions'], 1e-12)

    def test_full_ols_matches_separate_fwl_example(self):
        # Independent two-unit design with a single late addition in unit 1.
        d = np.array([2, 2, 2, 4, 4, 4, 5, 5, 5, 5, 5, 5], dtype=float)
        utility = np.array([0] * 6 + [1] * 6)
        x = np.column_stack([np.ones(12), utility, d])
        y = .7 * d + 10 * utility + 4
        self.assertAlmostEqual(np.linalg.lstsq(x, y, rcond=None)[0][2], .7)
        y[utility == 0] += 27
        y[utility == 1] -= 42
        self.assertAlmostEqual(np.linalg.lstsq(x, y, rcond=None)[0][2], .7)

    def test_heterogeneous_effect_weight_identity(self):
        result = a.fixed_effect_illustration()
        self.assertAlmostEqual(result['level_effect_weights_sum'], 1)
        self.assertGreater(result['negative_level_effect_weight_count'], 0)
        self.assertAlmostEqual(result['constructed_effects_zero_or_one_slope'], result['negative_level_effect_weight_sum'])
        self.assertLess(result['constructed_effects_zero_or_one_slope'], 0)

    def test_source_counts_and_donor_aggregates(self):
        rows = a.read_rows('reported_estimates.csv')
        self.assertEqual(len(rows), 50)
        self.assertEqual(len({r['id'] for r in rows}), 50)
        self.assertTrue(all(float(r['se']) > 0 for r in rows))
        rows = a.read_rows('donor_diagnostics.csv')
        residential = [r for r in rows if r['outcome'] == 'residential']
        industrial = [r for r in rows if r['outcome'] == 'industrial']
        self.assertEqual((len(residential), len(industrial)), (41, 42))
        # Independent aggregate reconciliation with published Appendix B summaries.
        self.assertEqual(np.median([int(r['positive_donors']) for r in residential]), 6)
        self.assertEqual(np.median([float(r['largest_weight']) for r in residential]), .341)
        self.assertEqual(np.median([float(r['pre_rmspe']) for r in residential]), 2.485)
        self.assertAlmostEqual(np.median([float(r['largest_weight']) for r in industrial]), .376)
        self.assertEqual(sum(float(r['largest_weight']) > .5 for r in residential), 7)

    def test_saved_figure_values_match_inputs(self):
        with (a.OUT / 'precision.csv').open() as stream:
            output = {r['id']: r for r in csv.DictReader(stream)}
        for row in a.read_rows('reported_estimates.csv'):
            saved = output[row['id']]
            center = (float(saved['normal_ci95_low']) + float(saved['normal_ci95_high'])) / 2
            halfwidth = (float(saved['normal_ci95_high']) - float(saved['normal_ci95_low'])) / 2
            self.assertAlmostEqual(center, float(row['estimate']), places=10)
            self.assertAlmostEqual(halfwidth / norm.isf(.025), float(row['se']), places=10)

    def test_bias_adjusted_bound_worst_case_coverage(self):
        se, bound, truth = 1.059, .5, 2
        # For estimate ~ N(truth+b, se^2), Pr(truth <= estimate+z*se+B).
        for bias in [-bound, 0, bound]:
            coverage = norm.cdf(norm.isf(.05) + (bias + bound) / se)
            self.assertGreaterEqual(coverage, .95 - 1e-12)
        self.assertAlmostEqual(norm.cdf(norm.isf(.05)), .95)


if __name__ == '__main__':
    unittest.main(verbosity=2)
