"""Exact Gaussian power in an original synthetic staggered-adoption panel."""

import csv
import json
from fractions import Fraction
from math import sqrt
from pathlib import Path
from statistics import NormalDist

NORMAL = NormalDist()
GROUPS = ("Early", "Late", "Never")
PERIODS = range(4)
ADOPTION = {"Early": 1, "Late": 2, "Never": 4}
CELLS = [(g, t) for g in GROUPS for t in PERIODS]
TREATED = [(g, t) for g, t in CELLS if t >= ADOPTION[g]]
OUT = Path(__file__).resolve().parent / "results"


def group_time_weights():
    """Average five 2x2 effects, each with its own pre-adoption baseline."""
    weights = dict.fromkeys(CELLS, Fraction(0))
    for group, time in TREATED:
        baseline = ADOPTION[group] - 1
        contrasts = [((group, time), 1), ((group, baseline), -1),
                     (("Never", time), -1), (("Never", baseline), 1)]
        for cell, sign in contrasts:
            weights[cell] += Fraction(sign, len(TREATED))
    return weights


def twfe_weights():
    """Balanced-panel TWFE weights from double-demeaning treatment."""
    treatment = {c: Fraction(int(c in TREATED)) for c in CELLS}
    group_mean = {g: sum(treatment[g, t] for t in PERIODS) / 4 for g in GROUPS}
    time_mean = {t: sum(treatment[g, t] for g in GROUPS) / 3 for t in PERIODS}
    grand_mean = sum(treatment.values()) / 12
    residual = {c: treatment[c] - group_mean[c[0]] - time_mean[c[1]]
                + grand_mean for c in CELLS}
    denominator = sum(value * value for value in residual.values())
    return {cell: value / denominator for cell, value in residual.items()}


def distribution(weights, effects, never_markets=25, sigma=10):
    """Independent cell means have variance sigma^2 / markets in that cohort."""
    mean = sum(float(weights[c]) * effects.get(c, 0) for c in CELLS)
    variance = sum(float(w) ** 2 * sigma ** 2
                   / (never_markets if c[0] == "Never" else 25)
                   for c, w in weights.items())
    return mean, sqrt(variance)


def rejection_probability(mean, se, alpha=0.05):
    """Two-sided zero-null z test with known standard error."""
    critical = NORMAL.inv_cdf(1 - alpha / 2)
    shift = mean / se
    return NORMAL.cdf(-critical - shift) + NORMAL.cdf(shift - critical)


def write_csv(name, rows):
    with (OUT / name).open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    OUT.mkdir(exist_ok=True)
    methods = {"Constant-effect TWFE": twfe_weights(),
               "Group-time average": group_time_weights()}
    scenarios = {"Constant harm": dict.fromkeys(TREATED, 6),
                 "Delayed harm": {("Early", 2): 15, ("Early", 3): 15}}
    rows = []
    for scenario, effects in scenarios.items():
        target = sum(effects.get(c, 0) for c in TREATED) / len(TREATED)
        for method, weights in methods.items():
            mean, se = distribution(weights, effects)
            probability = rejection_probability(mean, se)
            rows.append({"scenario": scenario, "method": method,
                         "target_usd": target, "estimator_mean_usd": mean,
                         "bias_usd": mean - target, "se_usd": se,
                         "rejection_probability": probability,
                         "nonrejection_probability": 1 - probability})
    write_csv("estimator_comparisons.csv", rows)
    support = []
    for n in (5, 10, 25, 100):
        mean, se = distribution(methods["Group-time average"], scenarios["Constant harm"], n)
        power = rejection_probability(mean, se)
        support.append({"never_treated_markets": n, "se_usd": se,
                        "power_at_six_dollars": power, "nonrejection_probability": 1 - power})
    write_csv("comparison_support.csv", support)
    curve = []
    for step in range(49):
        effect = step / 4
        row = {"effect_usd": effect}
        for n in (5, 25):
            mean, se = distribution(methods["Group-time average"], dict.fromkeys(TREATED, effect), n)
            row[f"power_n{n}"] = rejection_probability(mean, se)
        curve.append(row)
    write_csv("power_curve.csv", curve)
    pretests = [{"pretrend_difference_usd": 2, "se_usd": se,
                 "probability_of_passing_zero_pretrend_test":
                 1 - rejection_probability(2, se)} for se in (1, 3)]
    write_csv("pretrend_checks.csv", pretests)
    write_csv("cell_weights.csv", [
        {"group": g, "period": t, "treated": int((g, t) in TREATED),
         "group_time_weight": float(methods["Group-time average"][g, t]),
         "twfe_weight": float(methods["Constant-effect TWFE"][g, t])}
        for g, t in CELLS])
    write_csv("synthetic_cell_means.csv", [
        {"scenario": name, "group": g, "period": t,
         "untreated_mean_usd": 100 + GROUPS.index(g) * 10 + 2 * t,
         "effect_usd": effects.get((g, t), 0),
         "observed_mean_usd": 100 + GROUPS.index(g) * 10 + 2 * t + effects.get((g, t), 0)}
        for name, effects in scenarios.items() for g, t in CELLS])
    summary = {"data_status": "Synthetic population means and known Gaussian sampling variances; no empirical estimates.",
               "unit": "Market-period average monthly fee per customer, USD.",
               "markets_per_treated_cohort": 25, "periods": 4, "market_period_noise_sd_usd": 10,
               "target": "Equal-weight mean effect across the five treated cohort-period cells.",
               "test": "Two-sided five-percent z test of a zero effect; known variance.",
               "comparisons": rows, "support": support, "pretests": pretests}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    for row in rows:
        print(f"{row['scenario']} | {row['method']}: mean={row['estimator_mean_usd']:.2f}, "
              f"SE={row['se_usd']:.3f}, rejection={row['rejection_probability']:.3f}")


if __name__ == "__main__":
    main()
