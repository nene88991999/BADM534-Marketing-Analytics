"""Exact moments for an invented human-calibration budget comparison.

Independent normal samples; no observed responses, simulation, or model calls.
The pilot-weighted estimator is an original teaching construction, not a
replication of PPI++ or of the auxiliary-bias paper.
"""
import csv
import json
from pathlib import Path


def compare(rho, human_shift=0.0, prediction_shift=0.5,
            budget=300, predictions=1000, prediction_cost=0.01, pilot=20):
    """Y = mu + rho*X + sqrt(1-rho**2)*epsilon; F = mu + b + X.

    Var(Y)=Var(F)=1. The inference and pilot samples may have an imposed
    shift in Y's mean, holding F's distribution fixed. The target population
    has no shift. One human response with its prediction costs one unit.
    An additional prediction costs prediction_cost units.
    """
    if not -1 <= rho <= 1 or pilot <= 3 or predictions <= 0:
        raise ValueError("Require |rho| <= 1, pilot > 3, and predictions > 0")
    remaining = budget - predictions * prediction_cost
    if remaining != int(remaining) or remaining <= pilot:
        raise ValueError("The budget must leave integer human counts above pilot")
    if budget != int(budget) or prediction_cost < 0:
        raise ValueError("Require an integer human-only budget and nonnegative cost")
    n = int(remaining)
    rows = []

    def record(method, humans, pilot_count, extra, bias, variance):
        rows.append(dict(method=method, rho=rho, human_shift=human_shift,
                         prediction_shift=prediction_shift, humans=humans,
                         pilot=pilot_count, predictions=extra,
                         cost=humans + pilot_count + prediction_cost * extra,
                         bias=bias, variance=variance, mse=variance + bias**2))

    record("human_only", int(budget), 0, 0, human_shift, 1 / budget)
    # Pool independent human outcomes and additional predictions as observations.
    pooled_bias = (n * human_shift + predictions * prediction_shift) / (n + predictions)
    record("naive_pool", n, 0, predictions, pooled_bias, 1 / (n + predictions))
    # Average predictions plus an independent average human-minus-prediction residual.
    record("unit_correction", n, 0, predictions, human_shift,
           2 * (1 - rho) / n + 1 / predictions)
    n -= pilot
    # Estimate the slope from m independent paired observations, with an intercept.
    # Under the normal model, Var(slope)=(1-rho**2)/(m-3).
    k = predictions / (n + predictions)
    expected_weight = k * rho
    weight_variance = k**2 * (1 - rho**2) / (pilot - 3)
    expected_weight_squared = expected_weight**2 + weight_variance
    variance = ((1 - 2 * rho * expected_weight + expected_weight_squared) / n
                + expected_weight_squared / predictions)
    record("pilot_weighted_correction", n, pilot, predictions, human_shift, variance)
    return rows


def main():
    output = Path(__file__).resolve().parent / "results"
    output.mkdir(exist_ok=True)
    rows = []
    for rho, shift in [(0.0, 0.0), (0.1, 0.0), (0.8, 0.0), (0.8, 0.2)]:
        rows.extend(compare(rho, shift))
    with (output / "calibration_budget.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (output / "calibration_scope.json").write_text(json.dumps({
        "data": "invented Gaussian population; exact unconditional moments",
        "target": "population mean of Y, in rating points",
        "loss": "mean squared error in squared rating points",
        "cost": "300 normalized units; human-prediction pair 1, extra prediction 0.01",
        "pilot_estimator": "independent OLS slope with intercept; no clipping",
        "selection_sensitivity": "human Y mean shifts 0.2, F distribution held fixed",
        "rows": len(rows), "model_calls": 0, "empirical_replication": False,
        "interval_coverage_evaluated": False
    }, indent=2) + "\n")
    for row in rows:
        print(f"rho={row['rho']:.1f}, shift={row['human_shift']:.1f}: "
              f"{row['method']}: MSE={row['mse']:.6f}, cost={row['cost']:.2f}")


if __name__ == "__main__":
    main()
