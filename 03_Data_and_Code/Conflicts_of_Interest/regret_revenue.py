"""Synthetic accounting examples; no platform data or welfare estimates."""

from fractions import Fraction
import json
from pathlib import Path


def calculate():
    # One hypothetical 100-minute block; category A has no clinical meaning.
    minutes_a = Fraction(31)
    minutes_b = Fraction(69)
    revenue_b = Fraction(1)  # Normalized revenue units per minute.
    allocations = []
    for revenue_a in (Fraction(1, 2), Fraction(1), Fraction(2)):
        gross_a = minutes_a * revenue_a
        total = gross_a + minutes_b * revenue_b
        allocations.append({
            "a_revenue_per_minute": float(revenue_a),
            "a_time_share": float(minutes_a / (minutes_a + minutes_b)),
            "a_gross_revenue_share": float(gross_a / total),
            "total_revenue_units": float(total),
        })

    # Equal rates benchmark: A and B each earn one revenue unit per minute.
    baseline = minutes_a + minutes_b
    counterfactuals = []
    for replacement in (Fraction(0), Fraction(1, 2), Fraction(1)):
        remaining = minutes_b + replacement * minutes_a
        counterfactuals.append({
            "replacement_fraction": float(replacement),
            "baseline_revenue_units": float(baseline),
            "counterfactual_revenue_units": float(remaining),
            "revenue_loss_share": float((baseline - remaining) / baseline),
        })

    # Independent hand calculations and boundary cases.
    assert len(allocations) == len(counterfactuals) == 3
    expected_shares = (31 / 169, 31 / 100, 62 / 131)
    for row, expected in zip(allocations, expected_shares):
        assert abs(row["a_gross_revenue_share"] - expected) < 1e-12
        assert row["a_time_share"] == 0.31
    remaining = [r["counterfactual_revenue_units"] for r in counterfactuals]
    assert remaining == [69, 84.5, 100]
    losses = [r["revenue_loss_share"] for r in counterfactuals]
    assert losses == [0.31, 0.155, 0]
    return {
        "status": "original synthetic illustration",
        "unit": "one hypothetical 100-minute block; normalized revenue units",
        "allocations": allocations,
        "counterfactuals": counterfactuals,
    }


if __name__ == "__main__":
    result = calculate()
    output = Path(__file__).resolve().parent / "results" / "regret_revenue.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
