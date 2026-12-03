"""Reported-table design sensitivity, not a replication of the utility panel.

Run: python analyze.py
Inputs: reported_estimates.csv, donor_diagnostics.csv. All scenarios are explicit.
Outputs: results/*.csv, results/summary.json, and four original scientific figures.
"""
from pathlib import Path
import csv
import json
import math

import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm, t

HERE = Path(__file__).resolve().parent
OUT = HERE / "results"
EXPOSURE = 100 * 456 / 6804  # Ratio of reported means, not mean of ratios.
GROWTH = 166.85 - 123.59
ALPHA = 0.05


def read_rows(name):
    with (HERE / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def write_rows(name, rows):
    with (OUT / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def zero_power(effect, se, alpha=ALPHA):
    critical = norm.isf(alpha / 2)
    return float(norm.sf(critical - effect / se) + norm.cdf(-critical - effect / se))


def exact_mde(se, desired=0.8, alpha=ALPHA):
    return float(brentq(lambda delta: zero_power(delta, se, alpha) - desired, 0, 20 * se))


def harm_exclusion_power(true_effect, margin, se, alpha=ALPHA):
    """Pr[estimate + z_(1-alpha) se < margin], se held fixed."""
    return float(norm.cdf((margin - true_effect) / se - norm.isf(alpha)))


def equivalence_power(true_effect, margin, se, alpha=ALPHA):
    """TOST probability, requiring the whole 90% CI inside (-margin, margin)."""
    lower = -margin + norm.isf(alpha) * se
    upper = margin - norm.isf(alpha) * se
    if lower >= upper:
        return 0.0
    return float(norm.cdf((upper - true_effect) / se) - norm.cdf((lower - true_effect) / se))


def selection_metrics(effect, se, alpha=ALPHA):
    """Sign and magnitude errors conditional on two-sided significance; effect > 0."""
    if effect <= 0:
        raise ValueError("A positive hypothesized effect is required")
    cutoff = norm.isf(alpha / 2) * se
    a, b = (cutoff - effect) / se, (-cutoff - effect) / se
    positive, negative = norm.sf(a), norm.cdf(b)
    probability = positive + negative
    absolute_moment = effect * (positive - negative) + se * (norm.pdf(a) + norm.pdf(b))
    return {
        "true_effect": effect, "se": se, "alpha": alpha,
        "power": float(probability), "type_s_given_significance": float(negative / probability),
        "type_m_given_significance": float(absolute_moment / (effect * probability)),
        "mean_given_positive_significance": float(effect + se * norm.pdf(a) / positive),
    }


def contrast_se(se_a, se_b, correlation):
    return math.sqrt(max(0, se_a**2 + se_b**2 - 2 * correlation * se_a * se_b))


def donor_bounds(number, largest):
    """Sharp HHI bounds from donor count and max weight (closure if weights > 0)."""
    if number < 2 or not 1 / number <= largest <= 1:
        raise ValueError("Infeasible donor summary")
    lower = largest**2 + (1 - largest)**2 / (number - 1)
    packed = math.floor(1 / largest)
    remainder = 1 - packed * largest
    upper = packed * largest**2 + remainder**2
    return lower, upper


def precision_table():
    output = []
    for row in read_rows("reported_estimates.csv"):
        estimate, se, clusters = float(row["estimate"]), float(row["se"]), int(row["clusters"])
        z = estimate / se
        df = clusters - 1  # Sensitivity reference, not a recovered author procedure.
        output.append({**row, "z": z, "normal_p": float(2 * norm.sf(abs(z))),
                       "t_g_minus_1_p": float(2 * t.sf(abs(z), df)),
                       "normal_ci95_low": estimate - norm.isf(.025) * se,
                       "normal_ci95_high": estimate + norm.isf(.025) * se,
                       "normal_upper95": estimate + norm.isf(.05) * se,
                       "t_ci95_low": estimate - t.isf(.025, df) * se,
                       "t_ci95_high": estimate + t.isf(.025, df) * se,
                       "mde80_normal": exact_mde(se), "mde90_normal": exact_mde(se, .9)})
    return output


def fixed_effect_illustration():
    """Exact synthetic design: first-entry stock lies in utility-FE span."""
    utilities = np.repeat(np.arange(4), 12)
    periods = np.tile(np.arange(12), 4)
    initial = np.array([2., 5., 3., 7.])[utilities]
    additions = ((utilities == 1) & (periods >= 5)) * 2.0
    additions += ((utilities == 2) & (periods >= 8)) * 3.0
    additions += ((utilities == 3) & (periods >= 7)) * 4.0
    stock = initial + additions
    nuisance = np.column_stack([np.eye(4)[utilities], np.eye(4)[periods % 4][:, 1:]])
    residualize = lambda value: value - nuisance @ np.linalg.lstsq(nuisance, value, rcond=None)[0]
    stock_residual = residualize(stock)
    slope = lambda outcome: float(stock_residual @ outcome / (stock_residual @ stock_residual))
    outcome = .5 * stock + 10 * utilities + np.sin(periods % 4)
    # Change every utility's first-entry level effect, leaving subsequent changes fixed.
    shifted = outcome + np.array([20., -11., 70., 4.])[utilities]
    level_weights = stock_residual * stock / (stock_residual @ stock_residual)
    # Deliberately constructed time-varying effects, not empirical effect estimates.
    varying_effects = (level_weights < 0).astype(float)
    return {"synthetic_utilities": 4, "synthetic_quarters_per_utility": 12,
            "slope_original": slope(outcome), "slope_changed_entry_effects": slope(shifted),
            "max_residual_initial_stock": float(np.max(np.abs(residualize(initial)))),
            "max_residual_difference_stock_vs_additions": float(np.max(np.abs(stock_residual - residualize(additions)))),
            "single_entry_all_utilities_residual_norm": float(np.linalg.norm(residualize(initial))),
            "level_effect_weights_sum": float(np.sum(level_weights)),
            "negative_level_effect_weight_count": int(np.sum(level_weights < -1e-12)),
            "negative_level_effect_weight_sum": float(np.sum(level_weights[level_weights < 0])),
            "constructed_effects_zero_or_one_slope": slope(varying_effects * stock)}


def run():
    OUT.mkdir(exist_ok=True)
    precision = precision_table()
    write_rows("precision.csv", precision)
    by_id = {r["id"]: r for r in precision}
    estimate, se = .261 * EXPOSURE, .158 * EXPOSURE
    reference = {"exposure_pp": EXPOSURE, "estimate_dollars_per_mwh": estimate, "se": se,
                 "ci95_low": estimate - norm.isf(.025) * se,
                 "ci95_high": estimate + norm.isf(.025) * se,
                 "upper95": estimate + norm.isf(.05) * se,
                 "t40_upper95": estimate + t.isf(.05, 40) * se,
                 "mde80": exact_mde(se), "mde90": exact_mde(se, .9),
                 "growth_denominator": GROWTH,
                 "growth_share_estimate": estimate / GROWTH,
                 "growth_share_upper95": (estimate + norm.isf(.05) * se) / GROWTH}
    detection = [{"true_effect_dollars_per_mwh": d, "power_05": zero_power(d, se),
                  "power_10": zero_power(d, se, .1)} for d in [.5, 1., 1.5, 2., 3., 4., 5.]]
    write_rows("detection_power.csv", detection)
    margins = []
    for margin in [1., 2., 3., 4., 5.]:
        for true_effect in [0., .5, 1., 2.]:
            gap = margin - true_effect
            required_se = gap / (norm.isf(.05) + norm.ppf(.8)) if gap > 0 else None
            margins.append({"harm_margin": margin, "true_effect": true_effect,
                            "harm_exclusion_power": harm_exclusion_power(true_effect, margin, se),
                            "tost_power": equivalence_power(true_effect, margin, se),
                            "se_for_80pct_harm_exclusion": required_se,
                            "relative_information_for_80pct": (se / required_se)**2 if required_se else None,
                            "observed_one_sided_p_for_below_margin": float(norm.cdf((estimate - margin) / se)),
                            "observed_excludes_margin_05": estimate + norm.isf(.05) * se < margin})
    write_rows("harm_exclusion.csv", margins)
    selection = [selection_metrics(d, se, alpha) for alpha in [.05, .10] for d in [.5, 1., 2., 3.]]
    write_rows("selection.csv", selection)
    contrasts = []
    pairs = [("other_minus_cloud", 1.042 - .158, .477, .160),
             ("recent_minus_full_residential", .371 - .261, .176, .158),
             ("industrial_minus_residential", .807 - .261, .238, .158)]
    for name, difference, se_a, se_b in pairs:
        for rho in [-1., -.5, 0., .5, .9, .95, 1.]:
            sd = contrast_se(se_a, se_b, rho)
            contrasts.append({"contrast": name, "difference": difference, "assumed_correlation": rho,
                              "se": sd, "ci95_low": difference - norm.isf(.025) * sd,
                              "ci95_high": difference + norm.isf(.025) * sd,
                              "p": float(2 * norm.sf(abs(difference) / sd)),
                              "mde80": exact_mde(sd)})
    write_rows("contrast_sensitivity.csv", contrasts)
    reported_p, difference = .101, 1.042 - .158
    reconstructions = []
    for label, reference_quantile in [("chi_square_1_equivalent_normal", norm.isf(reported_p / 2)),
                                      ("F_1_40_equivalent_t40", t.isf(reported_p / 2, 40))]:
        inferred_se = difference / reference_quantile
        critical = norm.isf(.025) if label.startswith("chi") else t.isf(.025, 40)
        inferred_rho = (.477**2 + .160**2 - inferred_se**2) / (2 * .477 * .160)
        reconstructions.append({"assumed_reference": label, "reported_p": reported_p,
                                "inferred_se_approx": inferred_se, "inferred_rho_approx": inferred_rho,
                                "ci95_low": difference - critical * inferred_se,
                                "ci95_high": difference + critical * inferred_se,
                                "mde80_normal_given_inferred_se": exact_mde(inferred_se)})
    write_rows("developer_contrast_reconstruction.csv", reconstructions)
    common_exposure = []
    for row_id in ["cloud_ratio_fe", "other_ratio_fe", "joint_all_high_ratio"]:
        row = by_id[row_id]
        for exposure in [1., 5., 10.]:
            common_exposure.append({"id": row_id, "hypothetical_exposure_pp": exposure,
                                    "estimate_dollars_per_mwh": float(row["estimate"]) * exposure,
                                    "se": float(row["se"]) * exposure,
                                    "upper95": row["normal_upper95"] * exposure,
                                    "mde80": row["mde80_normal"] * exposure})
    write_rows("common_exposure_scenarios.csv", common_exposure)
    multiplicity = []
    # Explicit candidate families; these do not reconstruct an unobserved analysis plan.
    families = {"two_primary_price_ratio_slopes": ["industrial_ratio_fe", "residential_ratio_fe"],
                "four_joint_ratio_operating_terms": ["joint_ratio_base", "joint_ratio_utilization", "joint_ratio_outage", "joint_ratio_experience"],
                "three_joint_mw_operating_interactions": ["joint_mw_utilization", "joint_mw_outage", "joint_mw_experience"]}
    for family, identifiers in families.items():
        size = len(identifiers)
        for identifier in identifiers:
            row = by_id[identifier]
            multiplicity.append({"candidate_family": family, "family_size": size, "id": identifier,
                                 "normal_p": row["normal_p"], "bonferroni_p": min(1., size * row["normal_p"]),
                                 "unadjusted_mde80": row["mde80_normal"],
                                 "bonferroni_mde80": exact_mde(float(row["se"]), alpha=.05 / size)})
    write_rows("multiplicity_sensitivity.csv", multiplicity)
    # Fitted SE itself is uncertain; factors are sensitivity values, not new estimates.
    se_scenarios = []
    for multiplier in [.75, 1., 1.25, 1.5, 2.]:
        sd = se * multiplier
        se_scenarios.append({"se_multiplier": multiplier, "se": sd,
                             "power_at_2": zero_power(2, sd), "mde80": exact_mde(sd),
                             "upper95": estimate + norm.isf(.05) * sd,
                             "power_exclude_2_when_true_0": harm_exclusion_power(0, 2, sd)})
    write_rows("se_sensitivity.csv", se_scenarios)
    bias = []
    for bound in [0., .5, 1., 2.]:
        # estimate = effect + bias + error, |bias| <= bound; worst downward bias = -bound.
        for target in [2., 4.]:
            bias.append({"absolute_bias_bound": bound, "harm_margin": target,
                         "bias_aware_upper95": estimate + norm.isf(.05) * se + bound,
                         "power_at_true_zero_under_worst_upward_bias":
                             float(norm.cdf((target - 2 * bound) / se - norm.isf(.05))),
                         "null_rejection_at_bias_magnitude_B": zero_power(-bound, se)})
    # A corrected upper bound adds B. Least favorable assurance is upward bias +B,
    # since then both the estimator and bound increase by B. Keep that distinction explicit.
    write_rows("bias_sensitivity.csv", bias)
    sales = []
    for utilization in [.10, .25, .50, .75, 1.]:
        effect = 2190 * utilization  # Hypothetical full 365/4-day quarter and net utility load.
        sales.append({"hypothetical_utilization": utilization, "hours_per_quarter": 2190,
                      "effect_mwh_per_mw": effect, "power": zero_power(effect, 493),
                      "p_test_this_effect": float(2 * norm.sf(abs(291 - effect) / 493)),
                      "inside_normal_ci95": abs(291 - effect) <= norm.isf(.025) * 493})
    write_rows("sales_scenarios.csv", sales)
    donors = []
    for row in read_rows("donor_diagnostics.csv"):
        count, largest = int(row["positive_donors"]), float(row["largest_weight"])
        lower, upper = donor_bounds(count, largest)
        donors.append({**row, "hhi_lower": lower, "hhi_upper": upper,
                       "effective_donors_lower": 1 / upper, "effective_donors_upper": 1 / lower})
    write_rows("donor_bounds.csv", donors)
    donor_summary = {}
    for outcome in ["residential", "industrial"]:
        rows = [r for r in donors if r["outcome"] == outcome]
        donor_summary[outcome] = {
            "utilities": len(rows), "largest_weight_above_half": sum(float(r["largest_weight"]) > .5 for r in rows),
            "largest_weight_at_least_half": sum(float(r["largest_weight"]) >= .5 for r in rows),
            "max_largest_weight": max(float(r["largest_weight"]) for r in rows),
            "median_effective_donors_lower": float(np.median([r["effective_donors_lower"] for r in rows])),
            "median_effective_donors_upper": float(np.median([r["effective_donors_upper"] for r in rows])),
            "pre_rmspe_max": max(float(r["pre_rmspe"]) for r in rows)}
    # Rounding intervals are sensitivity bounds, not probabilistic intervals.
    rounding = []
    for name, coefficient, coef_step, reported_se, se_step, df in [
        ("residential_ratio_fe", .261, .001, .158, .001, 40),
        ("residential_recent_mw", .004, .001, .002, .001, 39)]:
        z_min = (coefficient - coef_step / 2) / (reported_se + se_step / 2)
        z_max = (coefficient + coef_step / 2) / (reported_se - se_step / 2)
        rounding.append({"id": name, "normal_p_min": float(2 * norm.sf(z_max)),
                         "normal_p_max": float(2 * norm.sf(z_min)),
                         "t_p_min": float(2 * t.sf(z_max, df)), "t_p_max": float(2 * t.sf(z_min, df))})
    write_rows("rounding_sensitivity.csv", rounding)
    summary = {"reference": reference, "donors": donor_summary,
               "synthetic_fixed_effects": fixed_effect_illustration(), "transcribed_estimates": len(precision),
               "recent_vs_full_correlation_for_5pct_positive_difference":
                   (.176**2 + .158**2 - ((.371 - .261) / norm.isf(.025))**2) / (2 * .176 * .158)}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n")
    make_figures(estimate, se, donors, by_id)
    print(json.dumps(summary, indent=2))


def make_figures(estimate, se, donors, by_id):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    navy, orange, gray = "#13294B", "#E84A27", "#667085"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False,
                         "axes.spines.right": False, "savefig.dpi": 170})

    def save(fig, name):
        fig.tight_layout()
        fig.savefig(OUT / (name + ".pdf"), bbox_inches="tight")
        fig.savefig(OUT / (name + ".png"), bbox_inches="tight")
        plt.close(fig)

    effects = np.linspace(0, 5, 201)
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
    axes[0].plot(effects, [zero_power(x, se) for x in effects], color=navy, label="Two-sided 5% test")
    axes[0].plot(effects, [zero_power(x, se, .1) for x in effects], "--", color=orange, label="Two-sided 10% test")
    axes[0].set(xlabel="True increase ($/MWh)", ylabel="Probability of detecting an effect", ylim=(0, 1))
    axes[1].plot(effects, [harm_exclusion_power(0, x, se) for x in effects], color=navy, label="True effect = $0/MWh")
    axes[1].plot(effects, [harm_exclusion_power(1, x, se) for x in effects], "--", color=orange, label="True effect = $1/MWh")
    axes[1].set(xlabel="Upper harm margin ($/MWh)", ylabel="Probability of excluding the margin", ylim=(0, 1))
    for ax in axes:
        ax.axhline(.8, color=gray, linestyle=":", linewidth=1)
        ax.legend(fontsize=9, loc="lower right")
    save(fig, "detection_and_reassurance")

    ids = ["residential_ratio_fe", "residential_recent_ratio", "cloud_ratio_fe", "other_ratio_fe",
           "joint_ratio_utilization", "joint_ratio_outage", "joint_ratio_experience"]
    labels = ["Residential, 2020–2025", "Residential, 2022–2025", "Four cloud developers", "Other developers",
              "High-utilization interaction", "High-outage interaction", "High-experience interaction"]
    fig, ax = plt.subplots(figsize=(9, 4.6))
    for y, identifier in enumerate(ids):
        row = by_id[identifier]
        ax.errorbar(float(row["estimate"]), y, xerr=norm.isf(.025) * float(row["se"]),
                    fmt="o" if y < 4 else "s", color=navy if y < 4 else orange, capsize=4)
    ax.set(yticks=np.arange(len(ids)), yticklabels=labels,
           xlabel="$/MWh per percentage point of capacity / peak demand\nPoint estimate and individual normal 95% confidence interval")
    ax.invert_yaxis()
    ax.axvline(0, linestyle=":", color=gray)
    save(fig, "ratio_precision")

    correlations = np.linspace(-1, 1, 401)
    fig, ax = plt.subplots(figsize=(8, 4))
    for name, difference, first_se, second_se, color, linestyle in [
        ("Other minus cloud developers", .884, .477, .160, navy, "-"),
        ("2022–2025 minus 2020–2025 residential", .110, .176, .158, orange, "--")]:
        sd = np.array([contrast_se(first_se, second_se, r) for r in correlations])
        ax.plot(correlations, difference - norm.isf(.025) * sd, color=color, linestyle=linestyle, label=name)
    ax.axhline(0, linestyle=":", color=gray)
    ax.set(xlabel="Assumed correlation between the two coefficient estimates",
           ylabel="Lower endpoint of normal 95% CI\n($/MWh per exposure percentage point)")
    ax.legend(fontsize=9)
    save(fig, "contrast_covariance")

    rows = sorted([r for r in donors if r["outcome"] == "residential"], key=lambda x: float(x["largest_weight"]), reverse=True)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(np.arange(1, 42), [float(r["largest_weight"]) for r in rows], "o", color=navy, markersize=4)
    ax.axhline(.5, linestyle="--", color=orange, label="Half of synthetic-control weight")
    ax.set(xlabel="Residential utility rank by largest donor weight (41 utilities)",
           ylabel="Largest donor weight", ylim=(0, .75))
    ax.legend(fontsize=9)
    save(fig, "donor_concentration")


if __name__ == "__main__":
    run()
