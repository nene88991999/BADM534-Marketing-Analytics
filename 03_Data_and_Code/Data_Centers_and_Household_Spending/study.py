"""Public spending comparisons around the arrival of Colossus in Memphis.

Run: python study.py [--download]
The comparisons are descriptive; the program does not certify causal attribution.
"""
from pathlib import Path
import argparse
import hashlib
import json
import os
import urllib.parse
import urllib.request

import numpy as np
import pandas as pd
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "results"
COMMIT = "f624a1d3eb7a0a30a12e07b0d8b12922ca352438"
FILES = {
    "Affinity - City - Monthly.csv": "0061bcfd4682640f39241476e001e36b2eb3776767485e168ed792abc84257c2",
    "GeoIDs - City.csv": "17b7559869d0c2d2d636fd898e23ee2c0fad215a691b35a2b5946c029581efd3",
    "GeoIDs - County.csv": "f27a110eb519b42c680d21f4d8f6ce8782ccc62b8441bfa65a3934997475d98d",
}
LABELS = {
    "spend_aer": "Arts, Entertainment, and Recreation",
    "spend_aap": "Apparel and Accessories",
    "spend_acf": "Accommodation and Food Services",
    "spend_retail_no_grocery": "Retail Excluding Grocery",
    "spend_all": "Total Card Spending",
    "spend_grf": "Grocery Spending",
}
CORE = list(LABELS)[:3]
PRE_START, PRE_END = "2022-01-01", "2024-02-01"
POST_START = "2024-11-01"
STARTS = ["2024-07-01", POST_START, "2025-06-01"]
METHODS = ["equal", "matched5", "synthetic"]
SEED = 5342026


def save_csv(frame, name):
    frame.to_csv(OUT / name, index=False, float_format="%.10g", lineterminator="\n")


def json_write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")


def inputs(download=False):
    RAW.mkdir(parents=True, exist_ok=True)
    for name, expected in FILES.items():
        path = RAW / name
        if download:
            url = (f"https://raw.githubusercontent.com/OpportunityInsights/"
                   f"EconomicTracker/{COMMIT}/data/" + urllib.parse.quote(name))
            with urllib.request.urlopen(url, timeout=60) as response:
                body = response.read()
            if hashlib.sha256(body).hexdigest() != expected:
                raise ValueError(f"Source checksum changed: {name}")
            path.write_bytes(body)
        if not path.exists():
            raise FileNotFoundError(f"Run python study.py --download: {name}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Local checksum mismatch: {name}")


def prepare():
    data = pd.read_csv(RAW / "Affinity - City - Monthly.csv", na_values=["."])
    geo = pd.read_csv(RAW / "GeoIDs - City.csv").set_index("cityid")
    crosswalk = pd.read_csv(RAW / "GeoIDs - County.csv")
    assert crosswalk.loc[crosswalk.cityid.eq(20), "countyfips"].tolist() == [47157]
    data["date"] = pd.to_datetime(data[["year", "month"]].assign(day=1))
    assert not data.duplicated(["cityid", "date"]).any()
    final = data.loc[data.provisional.eq(0)].copy()
    dates = pd.date_range(PRE_START, "2026-05-01", freq="MS")
    coverage, eligible = [], []
    for city in geo.index:
        block = final.loc[final.cityid.eq(city)].set_index("date").reindex(dates)
        valid = bool(block[list(LABELS)].notna().all().all())
        reason = "eligible" if valid else "incomplete monthly coverage"
        if city == 20:
            reason = "target: Shelby County"
        elif city == 30:
            reason = "excluded: shared TVA wholesale exposure"
        elif valid:
            eligible.append(int(city))
        coverage.append({"cityid": city, "cityname": geo.loc[city, "cityname"],
                         "complete": valid, "reason": reason})
    assert final.loc[final.cityid.eq(20) & final.date.isin(dates), list(LABELS)].notna().all().all()
    assert (final[list(LABELS)].dropna() > -1).all().all()
    series = {k: (100 * np.log1p(final.pivot(index="date", columns="cityid", values=k))).sort_index()
              for k in LABELS}
    save_csv(pd.DataFrame(coverage), "coverage.csv")
    return series, geo, eligible, {
        "source_rows": len(data), "source_cities": int(data.cityid.nunique()),
        "metadata_cities": len(geo), "comparison_areas": len(eligible),
        "latest_final_month": str(final.date.max().date()),
        "latest_source_month": str(data.date.max().date()),
        "target_county_fips": "47157", "target_county_name": "Shelby County, Tennessee",
        "source_is_household_microdata": False, "causal_attribution_established": False,
    }


def weights(series, target, donors, method, end=PRE_END):
    """Fit all outcome weights with pre-period information only."""
    frames = [series[k].loc[PRE_START:end, [target] + donors] for k in CORE]
    matrix = []
    for frame in frames:
        centered = frame - frame.mean()
        scale = max(float(centered[target].std(ddof=0)), 1e-8)
        matrix.append(centered.to_numpy() / scale)
    joined = np.vstack(matrix)
    y, x = joined[:, 0], joined[:, 1:]
    n = len(donors)
    w = np.ones(n) / n
    if method == "matched5":
        positions = np.argsort(np.mean((x - y[:, None]) ** 2, axis=0), kind="stable")[:5]
        w = np.zeros(n)
        w[positions] = 1 / len(positions)
    elif method == "synthetic":
        def objective(v):
            residual = x @ v - y
            return float(np.mean(residual ** 2) + 0.05 * (v @ v))

        def gradient(v):
            return 2 * x.T @ (x @ v - y) / len(y) + 0.1 * v

        solved = minimize(objective, w, jac=gradient, method="SLSQP",
                          bounds=[(0, 1)] * n,
                          constraints={"type": "eq", "fun": lambda v: v.sum() - 1,
                                       "jac": lambda v: np.ones(n)},
                          options={"ftol": 1e-12, "maxiter": 2000})
        if not solved.success:
            raise RuntimeError(solved.message)
        w = np.clip(solved.x, 0, 1)
        w /= w.sum()
    elif method != "equal":
        raise ValueError(method)
    return pd.Series(w, index=donors)


def paths(series, target, w, baseline_end=PRE_END):
    result = {}
    for key in LABELS:
        frame = series[key]
        comparison = frame[w.index].to_numpy() @ w.to_numpy()
        gap = frame[target] - comparison
        offset = gap.loc[PRE_START:baseline_end].mean()
        result[key] = pd.DataFrame({"observed": frame[target], "comparison": comparison + offset,
                                    "gap": gap - offset}, index=frame.index)
    return result


def specifications(all_paths, target):
    rows = []
    for method, by_outcome in all_paths.items():
        for key, frame in by_outcome.items():
            for start in STARTS:
                for horizon in [6, 12]:
                    months = pd.date_range(start, periods=horizon, freq="MS")
                    sample = frame.loc[months]
                    assert len(sample) == horizon and sample.notna().all().all()
                    gap = float(sample.gap.mean())
                    pre = frame.loc[PRE_START:PRE_END]
                    observed = float(sample.observed.mean() - pre.observed.mean())
                    benchmark = float(sample.comparison.mean() - pre.comparison.mean())
                    rows.append({"target": target, "outcome": key, "method": method,
                                 "start": start, "months": horizon,
                                 "end": str(months[-1].date()), "gap_log_points": gap,
                                 "relative_gap_pct": 100 * np.expm1(gap / 100),
                                 "observed_change_log_points": observed,
                                 "comparison_change_log_points": benchmark})
    return pd.DataFrame(rows)


def stability_interval(values, block, rng, draws=5000):
    """Conditional stability of a fixed comparison, not a causal confidence interval."""
    values = np.asarray(values)
    starts = rng.integers(0, len(values), size=(draws, int(np.ceil(len(values) / block))))
    indexes = (starts[:, :, None] + np.arange(block)) % len(values)
    samples = values[indexes.reshape(draws, -1)[:, :len(values)]].mean(axis=1)
    return np.quantile(samples, [0.025, 0.975])


def draw_figures(all_paths, spec, placebo, stability):
    os.environ.setdefault("MPLCONFIGDIR", str(OUT / ".mplcache"))
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "figure.facecolor": "#EADCC9", "axes.facecolor": "#EADCC9",
                         "text.color": "#13294B", "axes.labelcolor": "#13294B"})
    figdir = OUT / "figures"
    figdir.mkdir(exist_ok=True)
    fig, axes = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
    for ax, key in zip(axes, CORE):
        frame = all_paths["synthetic"][key].loc[PRE_START:"2026-05-01"]
        ax.plot(frame.index, frame.observed, color="#FF5F05", label="Shelby County")
        ax.plot(frame.index, frame.comparison, "--", color="#13294B", label="Synthetic comparison")
        ax.axvspan(pd.Timestamp("2024-03-01"), pd.Timestamp("2024-11-01"), color="grey", alpha=.13)
        ax.axvline(pd.Timestamp(POST_START), color="#13294B", linestyle=":")
        ax.set_title(LABELS[key], loc="left", fontsize=12)
        ax.set_ylabel("Log index × 100")
    axes[0].legend(frameon=False, ncol=2, fontsize=10)
    fig.suptitle("Discretionary Card Spending Around Colossus", fontsize=17)
    fig.text(.5, .012, "Nominal residence-based indexes. Shading: project arrival and rollout. Dotted line: primary post-period.", ha="center", fontsize=9)
    fig.tight_layout(rect=(0, .03, 1, .96))
    fig.savefig(figdir / "spending_paths.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 6))
    for i, (key, label) in enumerate(LABELS.items()):
        selected = spec.loc[spec.outcome.eq(key)].sort_values("gap_log_points")
        y = np.linspace(i-.2, i+.2, len(selected))
        ax.scatter(selected.gap_log_points, y, color="#FF5F05", alpha=.75, s=22)
        primary = selected.loc[selected.method.eq("synthetic") & selected.start.eq(POST_START) & selected.months.eq(12)]
        ax.scatter(primary.gap_log_points, [i], color="#13294B", marker="D", s=55, zorder=4)
    ax.axvline(0, color="grey", lw=1)
    ax.set_yticks(range(6), list(LABELS.values()))
    ax.invert_yaxis()
    ax.set_xlabel("Memphis-minus-comparison change (log points)")
    ax.set_title("All 108 Specified Comparisons", loc="left", fontsize=17)
    fig.text(.98, .02, "Orange: 18 estimates per outcome. Blue diamond: primary method and window. Descriptive comparisons.", ha="right", fontsize=9)
    fig.tight_layout(rect=(0, .06, 1, 1))
    fig.savefig(figdir / "specification_ranges.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 4.8))
    values = placebo.loc[placebo.statistic.eq("minimum_discretionary"), "gap_log_points"]
    observed = spec.loc[spec.outcome.isin(CORE), "gap_log_points"].min()
    ax.hist(values, bins=12, color="#13294B", alpha=.8)
    ax.axvline(observed, color="#FF5F05", lw=2, label="Memphis minimum")
    ax.set_xlabel("Smallest gap across 54 discretionary specifications (log points)")
    ax.set_ylabel("Comparison areas")
    ax.set_title("Searching for a Decline Also Finds Placebo Declines", loc="left", fontsize=15)
    ax.legend(frameon=False)
    fig.text(.5, .015, "Geographic placebos are diagnostics; nonrandom locations prevent a randomization interpretation.", ha="center", fontsize=9)
    fig.tight_layout(rect=(0, .04, 1, 1))
    fig.savefig(figdir / "search_placebos.png", dpi=180)
    plt.close(fig)


def main(download=False):
    OUT.mkdir(parents=True, exist_ok=True)
    inputs(download)
    series, geo, donors, coverage = prepare()
    w = {m: weights(series, 20, donors, m) for m in METHODS}
    all_paths = {m: paths(series, 20, v) for m, v in w.items()}
    spec = specifications(all_paths, 20)
    save_csv(spec, "specifications.csv")
    ranking = spec.loc[spec.outcome.isin(CORE)].sort_values("gap_log_points", kind="stable").reset_index(drop=True)
    ranking.insert(0, "rank", np.arange(1, len(ranking) + 1))
    save_csv(ranking, "ranked_discretionary_estimates.csv")
    weights_table = pd.DataFrame(w).rename_axis("cityid").join(geo[["cityname", "stateabbrev"]]).reset_index()
    save_csv(weights_table, "comparison_weights.csv")
    time_rows = []
    for method, by_outcome in all_paths.items():
        for key, frame in by_outcome.items():
            part = frame.loc[PRE_START:"2026-05-01"].reset_index()
            part["outcome"], part["method"] = key, method
            time_rows.append(part)
    save_csv(pd.concat(time_rows), "monthly_paths.csv")

    validation, stability, leaveout = [], [], []
    rng = np.random.default_rng(SEED)
    primary_months = pd.date_range(POST_START, periods=12, freq="MS")
    for method in METHODS:
        train_w = weights(series, 20, donors, method, end="2023-08-01")
        heldout = paths(series, 20, train_w, baseline_end="2023-08-01")
        for key in LABELS:
            errors = heldout[key].loc["2023-09-01":PRE_END, "gap"]
            validation.append({"method": method, "outcome": key,
                               "holdout_rmse": float(np.sqrt(np.mean(errors ** 2))),
                               "holdout_mean_gap": float(errors.mean())})
    for key in LABELS:
        frame = all_paths["synthetic"][key]
        for block in [3, 6]:
            low, high = stability_interval(frame.loc[primary_months, "gap"], block, rng)
            stability.append({"outcome": key, "block_months": block,
                              "gap_log_points": float(frame.loc[primary_months, "gap"].mean()),
                              "conditional_low": low, "conditional_high": high})
    for omitted in w["synthetic"].sort_values(ascending=False).head(5).index:
        other = [i for i in donors if i != omitted]
        alt = paths(series, 20, weights(series, 20, other, "synthetic"))
        for key in LABELS:
            leaveout.append({"omitted_cityid": omitted, "omitted_city": geo.loc[omitted, "cityname"],
                             "outcome": key, "gap_log_points": float(alt[key].loc[primary_months, "gap"].mean())})
    save_csv(pd.DataFrame(validation), "preperiod_validation.csv")
    save_csv(pd.DataFrame(stability), "conditional_stability.csv")
    save_csv(pd.DataFrame(leaveout), "leave_one_out.csv")

    placebo_rows, placebo_full = [], []
    for target in donors:
        other = [i for i in donors if i != target]
        fitted = {m: paths(series, target, weights(series, target, other, m)) for m in METHODS}
        pspec = specifications(fitted, target)
        placebo_full.append(pspec)
        pcore = pspec.loc[pspec.outcome.isin(CORE)]
        primary = pspec.loc[pspec.outcome.eq("spend_aer") & pspec.method.eq("synthetic") & pspec.start.eq(POST_START) & pspec.months.eq(12)]
        for statistic, value in [("primary_recreation", primary.gap_log_points.iloc[0]),
                                 ("minimum_discretionary", pcore.gap_log_points.min())]:
            placebo_rows.append({"target": target, "cityname": geo.loc[target, "cityname"],
                                 "statistic": statistic, "gap_log_points": value})
    placebo = pd.DataFrame(placebo_rows)
    save_csv(placebo, "placebo_statistics.csv")
    save_csv(pd.concat(placebo_full), "placebo_specifications.csv")
    primary = spec.loc[spec.method.eq("synthetic") & spec.start.eq(POST_START) & spec.months.eq(12)]
    save_csv(primary, "primary_results.csv")
    minimum = ranking.iloc[0].to_dict()
    minimum["rank"] = int(minimum["rank"])
    minimum["target"] = int(minimum["target"])
    minimum["months"] = int(minimum["months"])
    summary = {**coverage, "seed": SEED, "source_commit": COMMIT,
               "pre_months": 26, "primary_post_months": 12,
               "specifications": len(spec), "discretionary_specifications": len(ranking),
               "negative_discretionary_estimates": int((ranking.gap_log_points < 0).sum()),
               "largest_observed_decline": minimum,
               "placebo_minima_at_least_as_negative": int((placebo.loc[placebo.statistic.eq("minimum_discretionary"), "gap_log_points"] <= minimum["gap_log_points"]).sum()),
               "placebo_targets": len(donors),
               "primary": primary.to_dict("records")}
    json_write("summary.json", summary)
    draw_figures(all_paths, spec, placebo, pd.DataFrame(stability))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true")
    main(parser.parse_args().download)
