"""Boundary and invariance checks for the separate mean-estimation example."""
import unittest
from calibration_budget import compare


class CalibrationChecks(unittest.TestCase):
    def test_exact_prediction_information(self):
        rows = {r["method"]: r for r in compare(1.0)}
        # With a perfect linear relationship, OLS learns the slope exactly.
        # Independent outcome-equivalent observations then add their precisions.
        r = rows["pilot_weighted_correction"]
        self.assertAlmostEqual(r["mse"], 1 / (r["humans"] + r["predictions"]))
        self.assertEqual(r["bias"], 0)

    def test_prediction_shift_cancels(self):
        a, b = compare(0.8, prediction_shift=0.5), compare(0.8, prediction_shift=5)
        for i in [0, 2, 3]:
            self.assertAlmostEqual(a[i]["mse"], b[i]["mse"])
        self.assertGreater(b[1]["mse"], a[1]["mse"])

    def test_zero_correlation_and_budget(self):
        rows = compare(0.0)
        for row in rows:
            self.assertEqual(row["cost"], 300)
        self.assertGreater(rows[3]["mse"], rows[0]["mse"])
        # Estimating a useless weight adds error beyond the 270-response mean.
        self.assertGreater(rows[3]["mse"], 1 / rows[3]["humans"])

    def test_selection_remains_after_correction(self):
        base, selected = compare(0.8), compare(0.8, human_shift=0.2)
        for i in [0, 2, 3]:
            self.assertAlmostEqual(selected[i]["bias"], 0.2)
            self.assertAlmostEqual(selected[i]["mse"] - base[i]["mse"], 0.04)


if __name__ == "__main__":
    unittest.main()
