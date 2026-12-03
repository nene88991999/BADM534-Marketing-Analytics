"""Source-table transformations and hypothetical household use; no panel fit."""
import csv
from math import asinh, expm1, isfinite
from pathlib import Path
from statistics import NormalDist

OUTPUT = Path(__file__).resolve().parent / "results"


def doubling_percent(coefficient, capacity_kw):
    """Exact log-response change when positive capacity in kW doubles."""
    if not isfinite(capacity_kw) or capacity_kw <= 0:
        raise ValueError("Require finite positive baseline capacity in kW")
    if not isfinite(coefficient):
        raise ValueError("Require a finite coefficient")
    change = asinh(2 * capacity_kw) - asinh(capacity_kw)
    return 100 * expm1(coefficient * change)


def write_csv(name, rows):
    with (OUTPUT / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    OUTPUT.mkdir(exist_ok=True)
    # Rana et al. (2026), Tables 2 column 4 and A.4; rounded reported inputs.
    exposure = 100 * 456 / 6804
    estimate, se = 0.261 * exposure, 0.158 * exposure
    upper = estimate + NormalDist().inv_cdf(0.95) * se
    # Consumption and a USD 2 monthly margin are hypothetical, fixed inputs.
    write_csv("electricity_household_translation.csv", [
        {"monthly_kwh": kwh, "fixed_monthly_margin_usd": 2.0,
         "implied_price_margin_usd_mwh": 2 / (kwh / 1000),
         "reference_estimate_usd_mwh": estimate,
         "normal_upper95_usd_mwh": upper,
         "implied_monthly_point_usd": estimate * kwh / 1000,
         "implied_monthly_upper95_usd": upper * kwh / 1000,
         "share_of_observed_growth": estimate / (166.85 - 123.59)}
        for kwh in [500, 1000, 1500]
    ])
    # Meeks et al. (2026), Tables 2 and 3: log-price ATT and clustered SE.
    write_csv("electricity_entry_transformations.csv", [
        {"sample": label, "log_price_att": beta, "clustered_se": s,
         "exp_att_minus_one_percent": 100 * expm1(beta)}
        for label, beta, s in [("all_utilities", 0.021, 0.008),
                              ("investor_owned_treated", 0.052, 0.014)]
    ])
    # Watten et al. (2026), Table 2 column 4; illustrative positive baselines.
    write_csv("electricity_capacity_transformations.csv", [
        {"baseline_capacity_kw": k, "ihs_coefficient": -0.035,
         "doubling_percent": doubling_percent(-0.035, k),
         "transformed_ar95_low_percent": doubling_percent(-0.121, k),
         "transformed_ar95_high_percent": doubling_percent(-0.014, k)}
        for k in [1, 1000, 100000]
    ])
    print("Wrote three source-transformation tables; no empirical re-estimation.")


if __name__ == "__main__":
    main()
