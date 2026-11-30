"""Independent checks: python -m unittest discover -s . -p 'test_study.py' -v."""
import unittest
import numpy as np
import pandas as pd
import study


class StudyChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        study.inputs()
        cls.series, cls.geo, cls.donors, cls.coverage = study.prepare()
        cls.w = study.weights(cls.series, 20, cls.donors, "synthetic")

    def test_weights_and_population(self):
        self.assertAlmostEqual(float(self.w.sum()), 1.0, places=12)
        self.assertGreaterEqual(float(self.w.min()), 0)
        self.assertEqual(len(self.donors), 50)
        self.assertNotIn(20, self.donors)
        self.assertNotIn(30, self.donors)
        self.assertNotIn(18, self.donors)

    def test_manual_reconstruction_from_raw_fractional_indexes(self):
        raw = pd.read_csv(study.RAW / "Affinity - City - Monthly.csv", na_values=["."])
        raw["date"] = pd.to_datetime(raw[["year", "month"]].assign(day=1))
        rows = raw.loc[raw.provisional.eq(0)].set_index(["date", "cityid"])
        output = pd.read_csv(study.OUT / "primary_results.csv").set_index("outcome")
        for key in study.LABELS:
            differences = []
            for start, end in [(study.PRE_START, study.PRE_END), ("2024-11-01", "2025-10-01")]:
                gaps = []
                for date in pd.date_range(start, end, freq="MS"):
                    observed = 1 + rows.loc[(date, 20), key]
                    log_comparison = sum(float(weight) * np.log(1 + rows.loc[(date, city), key])
                                         for city, weight in self.w.items())
                    gaps.append(100 * (np.log(observed) - log_comparison))
                differences.append(np.mean(gaps))
            self.assertAlmostEqual(differences[1] - differences[0], output.loc[key, "gap_log_points"], places=7)

    def test_post_period_cannot_change_weights(self):
        altered = {k: v.copy() for k, v in self.series.items()}
        for frame in altered.values():
            frame.loc["2024-03-01":, :] += 1000
        other = study.weights(altered, 20, self.donors, "synthetic")
        np.testing.assert_allclose(other, self.w, atol=1e-12)

    def test_synthetic_known_change(self):
        dates = pd.date_range("2022-01-01", "2026-05-01", freq="MS")
        frame = pd.DataFrame({1: np.zeros(len(dates)), 2: np.zeros(len(dates)), 3: np.zeros(len(dates))}, index=dates)
        frame.loc["2024-11-01":, 1] = -10
        synthetic = {key: frame.copy() for key in study.LABELS}
        w = study.weights(synthetic, 1, [2, 3], "synthetic")
        calculated = study.paths(synthetic, 1, w)["spend_aer"]
        self.assertAlmostEqual(calculated.loc["2024-11-01":"2025-10-01", "gap"].mean(), -10)
        self.assertAlmostEqual(calculated.loc[study.PRE_START:study.PRE_END, "gap"].mean(), 0)

    def test_complete_specification_grid(self):
        spec = pd.read_csv(study.OUT / "specifications.csv")
        rank = pd.read_csv(study.OUT / "ranked_discretionary_estimates.csv")
        self.assertEqual(len(spec), 108)
        self.assertEqual(len(rank), 54)
        self.assertFalse(spec.duplicated(["outcome", "method", "start", "months"]).any())
        self.assertTrue(rank.gap_log_points.is_monotonic_increasing)
        self.assertAlmostEqual(rank.gap_log_points.iloc[0], spec.loc[spec.outcome.isin(study.CORE), "gap_log_points"].min())
        np.testing.assert_allclose(spec.observed_change_log_points - spec.comparison_change_log_points,
                                   spec.gap_log_points, atol=1e-7)

    def test_placebo_selection_comparison(self):
        all_specs = pd.read_csv(study.OUT / "placebo_specifications.csv")
        summaries = pd.read_csv(study.OUT / "placebo_statistics.csv")
        self.assertEqual(len(all_specs), 5400)
        self.assertEqual(set(all_specs.target), set(self.donors))
        selected = all_specs.loc[all_specs.outcome.isin(study.CORE)].groupby("target").gap_log_points.min()
        released = summaries.loc[summaries.statistic.eq("minimum_discretionary")].set_index("target").gap_log_points
        np.testing.assert_allclose(selected.sort_index(), released.sort_index())

    def test_fixed_series_bootstrap(self):
        lower, upper = study.stability_interval(np.full(12, -7.0), 3, np.random.default_rng(12))
        self.assertEqual(lower, -7)
        self.assertEqual(upper, -7)


if __name__ == "__main__":
    unittest.main()
