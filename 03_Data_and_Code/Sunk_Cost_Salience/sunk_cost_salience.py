"""Exact synthetic comparison of subscription-fee salience and current value.

Run with Python 3; no external packages or customer records are required.
Dollar values are imposed teaching inputs, not estimates from a paper.
"""
import csv
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results"
FEE = 40                 # Already paid and irrecoverable in every choice.
NET_PRICE = 25           # Price after all current membership discounts.
MARGINAL_COST = 20
PRESSURE = 10            # Added to the choice score, not to customer value.
GROUPS = [(18, 25), (22, 25), (28, 25), (35, 25)]


def evaluate(salience):
    rows = []
    for value, customers in GROUPS:
        prospective_surplus = value - NET_PRICE
        score = prospective_surplus + salience
        buy = score >= 0
        # The past fee appears in both alternatives and cancels.
        assert (value - NET_PRICE - FEE) - (-FEE) == prospective_surplus
        rows.append({
            "current_value_usd": value,
            "customers": customers,
            "choice_score_usd": score,
            "buyers": customers * int(buy),
            "negative_surplus_buyers": customers * int(buy and prospective_surplus < 0),
            "spending_usd": customers * NET_PRICE * int(buy),
            "contribution_usd": customers * (NET_PRICE - MARGINAL_COST) * int(buy),
            "customer_surplus_usd": customers * prospective_surplus * int(buy),
        })
    totals = {key: sum(row[key] for row in rows) for key in (
        "buyers", "negative_surplus_buyers", "spending_usd",
        "contribution_usd", "customer_surplus_usd")}
    return rows, totals


def main():
    OUT.mkdir(exist_ok=True)
    results = {}
    for name, pressure in [("prospective_value", 0), ("fee_salience", PRESSURE)]:
        rows, totals = evaluate(pressure)
        results[name] = totals
        with (OUT / f"{name}.csv").open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    base, salient = results["prospective_value"], results["fee_salience"]
    # Independent group arithmetic checks the consequence of the choice rule.
    assert base["buyers"] == 50 and salient["buyers"] == 100
    assert base["customer_surplus_usd"] == 25 * (3 + 10) == 325
    assert salient["customer_surplus_usd"] == 25 * (-7 - 3 + 3 + 10) == 75
    assert salient["negative_surplus_buyers"] == 50
    results["change"] = {key: salient[key] - base[key] for key in base}
    (OUT / "comparison.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
