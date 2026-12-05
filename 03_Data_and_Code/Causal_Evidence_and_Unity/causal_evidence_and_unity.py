"""Exact synthetic examples: separate screens and joint counterfactual outcomes."""
from pathlib import Path
import csv
import json

OUT = Path(__file__).resolve().parent / "outputs"


def write_csv(name, rows):
    with (OUT / name).open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    OUT.mkdir(exist_ok=True)
    # These are stipulated screens on three policies, with equal policy weights.
    policies = [
        {"policy": "A", "clear_price": 1, "effective_refusal": 1, "refund_access": 0},
        {"policy": "B", "clear_price": 1, "effective_refusal": 0, "refund_access": 1},
        {"policy": "C", "clear_price": 0, "effective_refusal": 1, "refund_access": 1},
    ]
    screens = ("clear_price", "effective_refusal", "refund_access")
    for row in policies:
        row["joint_pass"] = int(all(row[key] for key in screens))
    assert [sum(row[key] for row in policies) for key in screens] == [2, 2, 2]
    assert sum(row["joint_pass"] for row in policies) == 0
    write_csv("policy_screens.csv", policies)

    # Joint potential-outcome counts in two synthetic populations of 100 people.
    # Outcome 1 means success. Each person has one Y(0), Y(1) pair.
    counts = {"A": {(0, 0): 60, (0, 1): 20, (1, 0): 0, (1, 1): 20},
              "B": {(0, 0): 40, (0, 1): 40, (1, 0): 20, (1, 1): 0}}
    cells, summaries = [], []
    for world, distribution in counts.items():
        people = [pair for pair, count in distribution.items() for _ in range(count)]
        assert len(people) == 100
        untreated = sum(y0 for y0, y1 in people)
        treated = sum(y1 for y0, y1 in people)
        harmed = sum(y1 < y0 for y0, y1 in people)
        benefited = sum(y1 > y0 for y0, y1 in people)
        assert (untreated, treated, treated - untreated) == (20, 40, 20)
        assert benefited - harmed == treated - untreated
        assert harmed == {"A": 0, "B": 20}[world]
        for (y0, y1), count in distribution.items():
            cells.append({"world": world, "y0": y0, "y1": y1, "people": count})
        summaries.append({"world": world, "people": len(people),
                          "untreated_success_share": untreated / 100,
                          "treated_success_share": treated / 100,
                          "average_effect": (treated - untreated) / 100,
                          "harmed_share": harmed / 100,
                          "benefited_share": benefited / 100})
    write_csv("joint_outcome_counts.csv", cells)
    write_csv("outcome_summaries.csv", summaries)
    metadata = {"status": "Synthetic exact population constructions; no fitted model or sampling experiment.",
                "policy_denominator": 3, "people_per_world": 100,
                "binary_harm_bounds": [max(0, .20 - .40), min(.20, 1 - .40)],
                "joint_screen_share_bounds": [0, 2 / 3],
                "scope": "Marginal truth does not identify a joint event or establish a common witness."}
    (OUT / "summary.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print("Each screen: 2/3 policies; all screens: 0/3 policies.")
    print("Both worlds: success .20 without treatment, .40 with treatment; ATE .20.")
    print("Harmed share: 0 in A, .20 in B. All exact-count checks passed.")


if __name__ == "__main__":
    main()
