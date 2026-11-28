"""Reconstruct checks from rounded published entries and synthetic counterexamples."""
from pathlib import Path
from decimal import Decimal
from itertools import combinations_with_replacement
import csv
import hashlib
import json
import math
from statistics import NormalDist

from scipy.stats import t

HERE = Path(__file__).resolve().parent
NORMAL = NormalDist()


def interval(text):
    """Closed rounding envelope; including both ties avoids false flags."""
    number = Decimal(text)
    half = Decimal(10) ** number.as_tuple().exponent / 2
    return float(number - half), float(number + half)


def overlaps(a, b):
    return max(a[0], b[0]) <= min(a[1], b[1])


def ratio_bounds(coefficient, standard_error):
    blo, bhi = interval(coefficient)
    slo, shi = interval(standard_error)
    if slo <= 0:
        raise ValueError("Positive standard-error envelope required")
    low_abs = 0 if blo <= 0 <= bhi else min(abs(blo), abs(bhi))
    return low_abs / shi, max(abs(blo), abs(bhi)) / slo


def p_envelope(coefficient, standard_error, df=None):
    low, high = ratio_bounds(coefficient, standard_error)
    tail = (lambda z: math.erfc(z / math.sqrt(2))) if df is None else (
        lambda z: 2 * t.sf(z, df))
    return float(tail(high)), float(tail(low))


def star_possible(p_range, stars):
    # Three stars: p<.01; two: .01<=p<.05; one: .05<=p<.10.
    low, high = {0: (.10, 1.01), 1: (.05, .10),
                 2: (.01, .05), 3: (0, .01)}[int(stars)]
    return p_range[0] < high and p_range[1] >= low


def interval_estimate(coefficient, standard_error):
    b, se = float(coefficient), float(standard_error)
    z = NORMAL.inv_cdf(.975)
    blo, bhi = interval(coefficient)
    _, shi = interval(standard_error)
    return {"estimate": b, "se": se, "lower95": b - z * se,
            "upper95": b + z * se,
            "rounding_outer_lower95": blo - z * shi,
            "rounding_outer_upper95": bhi + z * shi}


def feasible_samples(n, low, high, mean, sd):
    """Exhaustive feasibility for small synthetic integer samples only."""
    if n > 8 or high - low > 7:
        raise ValueError("This teaching enumeration is deliberately bounded")
    mean_bounds, sd_bounds = interval(mean), interval(sd)
    solutions = []
    for values in combinations_with_replacement(range(low, high + 1), n):
        m = sum(values) / n
        s = math.sqrt(sum((x - m) ** 2 for x in values) / (n - 1))
        if mean_bounds[0] <= m <= mean_bounds[1] and sd_bounds[0] <= s <= sd_bounds[1]:
            solutions.append(values)
    return solutions


def save_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    output = HERE / "results"
    output.mkdir(exist_ok=True)
    source = HERE / "data" / "reported_coefficients.csv"
    with source.open(newline="", encoding="utf-8") as stream:
        entries = list(csv.DictReader(stream))
    checks = []
    for row in entries:
        normal = p_envelope(row["coefficient"], row["standard_error"])
        student = p_envelope(row["coefficient"], row["standard_error"],
                             int(row["utilities"]) - 1)
        checks.append({**row, "normal_p_min": normal[0], "normal_p_max": normal[1],
                       "normal_stars_compatible": star_possible(normal, row["stars"]),
                       "student_p_min": student[0], "student_p_max": student[1],
                       "student_stars_compatible": star_possible(student, row["stars"])})
    save_csv(output / "coefficient_checks.csv", checks)
    by_id = {row["id"]: row for row in entries}
    intervals = []
    for key in ("T2_C4", "T4_C4_cloud", "T4_C4_other", "T7_C1"):
        row = by_id[key]
        intervals.append({"id": key, "units": row["units"],
                          **interval_estimate(row["coefficient"], row["standard_error"])})
    save_csv(output / "reported_intervals.csv", intervals)

    # A difference needs its covariance. These are bounds, not a fitted covariance.
    difference = 1.042 - .158
    se_min, se_max = abs(.477 - .160), .477 + .160
    contrast = {"difference": difference, "se_min": se_min, "se_max": se_max,
                "normal_p_min": math.erfc(difference / se_min / math.sqrt(2)),
                "normal_p_max": math.erfc(difference / se_max / math.sqrt(2)),
                "reported_wald_p": .101, "reported_p_rounding": interval("0.101")}
    exposure = 100 * 456 / 6804
    price_growth = 166.85 - 123.59
    arithmetic = {"reference_exposure_pp": exposure,
                  "reference_price_change": .261 * exposure,
                  "observed_growth": price_growth,
                  "reference_share_percent": 100 * .261 * exposure / price_growth,
                  "unallocated_remainder_percent": 100 * (1 - .261 * exposure / price_growth),
                  "table_text_rounding_overlap": overlaps(interval("0.261"), interval("0.28")),
                  "all_residential_columns_positive": all(
                      float(row["coefficient"]) > 0 for row in entries if row["table"] == "2"),
                  "table5_combined_MW": .028 - .005 - .010 - .015,
                  "table5_combined_ratio": 1.326 - .675 - .365 - .521,
                  "cost_utilities": 22, "sales_utilities": 42,
                  "cost_observations": 377, "sales_observations": 648}
    synthetic = []
    for mean, sd in (("2.25", "0.50"), ("2.26", "0.50"), ("2.25", "0.60")):
        solutions = feasible_samples(4, 1, 4, mean, sd)
        synthetic.append({"scenario": "synthetic integer sample", "n": 4,
                          "mean": mean, "sd": sd, "solutions": len(solutions),
                          "example": list(solutions[0]) if solutions else None})
    # Equal utility averages coexist with different household bills.
    bills = [{"scenario": "synthetic equal incidence", "household_1_bill": 102,
              "household_2_bill": 102, "MWh_per_household": 1},
             {"scenario": "synthetic unequal incidence", "household_1_bill": 150,
              "household_2_bill": 54, "MWh_per_household": 1}]
    for row in bills:
        row["total_revenue"] = row["household_1_bill"] + row["household_2_bill"]
        row["utility_price"] = row["total_revenue"] / (2 * row["MWh_per_household"])
        row["largest_bill_change_from_100"] = max(row["household_1_bill"], row["household_2_bill"]) - 100
    save_csv(output / "synthetic_household_incidence.csv", bills)
    result = {"contrast": contrast, "arithmetic": arithmetic, "synthetic_feasibility": synthetic,
              "coefficient_rows": len(entries),
              "normal_incompatible": [r["id"] for r in checks if not r["normal_stars_compatible"]],
              "student_incompatible": [r["id"] for r in checks if not r["student_stars_compatible"]],
              "inference_scope": "Rounded published summaries; normal and G-1 Student references are sensitivity assumptions, not a re-estimation of the original design."}
    (output / "summary.json").write_text(json.dumps(result, indent=2) + "\n")
    outputs = ["coefficient_checks.csv", "reported_intervals.csv", "synthetic_household_incidence.csv", "summary.json"]
    manifest = {"input_sha256": digest(source), "program_sha256": digest(__file__),
                "outputs": {name: digest(output / name) for name in outputs},
                "raw_panel_used": False, "upstream_code_executed": False}
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
