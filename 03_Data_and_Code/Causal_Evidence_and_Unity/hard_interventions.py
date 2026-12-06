"""Exact synthetic intervention equivalence and different individual harms.

Adapted from the fair-noise construction in Bareinboim et al. (2022)
and Emadi (2026, arXiv:2605.02177v2). No empirical data or simulation.
"""
import csv
import json
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

OUTPUT = Path(__file__).resolve().parent / "outputs"
STATES = list(product((0, 1), repeat=2))
SETTINGS = list(product((None, 0, 1), repeat=2))
MASS = Fraction(1, 4)


def response(world, x, uy):
    return uy if world == "A" else x ^ uy


def joint_law(world, fixed_x=None, fixed_y=None):
    law = Counter({state: Fraction(0) for state in STATES})
    for ux, uy in STATES:
        x = ux if fixed_x is None else fixed_x
        y = response(world, x, uy) if fixed_y is None else fixed_y
        law[x, y] += MASS
    return law


def counterfactual_law(world):
    law = Counter({state: Fraction(0) for state in STATES})
    for ux, uy in STATES:
        law[response(world, 0, uy), response(world, 1, uy)] += MASS
    return law


def write_csv(name, rows):
    with (OUTPUT / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    OUTPUT.mkdir(exist_ok=True)
    intervention_rows, counterfactual_rows, summaries = [], [], []
    for fixed_x, fixed_y in SETTINGS:
        laws = {w: joint_law(w, fixed_x, fixed_y) for w in ("A", "B")}
        assert laws["A"] == laws["B"]
        for world, law in laws.items():
            assert sum(law.values()) == 1
            for (x, y), probability in sorted(law.items()):
                intervention_rows.append(dict(
                    world=world,
                    fixed_x="natural" if fixed_x is None else fixed_x,
                    fixed_y="natural" if fixed_y is None else fixed_y,
                    x=x, y=y, probability=str(probability)))
    for world in ("A", "B"):
        law = counterfactual_law(world)
        for (y0, y1), probability in sorted(law.items()):
            counterfactual_rows.append(dict(
                world=world, y0=y0, y1=y1, probability=str(probability)))
        p0 = sum(p * y0 for (y0, y1), p in law.items())
        p1 = sum(p * y1 for (y0, y1), p in law.items())
        assert p0 == p1 == Fraction(1, 2)
        assert law[0, 1] - law[1, 0] == p1 - p0
        summaries.append(dict(world=world, success_without=str(p0),
                              success_with=str(p1), average_effect=str(p1-p0),
                              harmed=str(law[1, 0]), helped=str(law[0, 1])))
    assert counterfactual_law("A")[1, 0] == 0
    assert counterfactual_law("B")[1, 0] == Fraction(1, 2)
    write_csv("hard_intervention_laws.csv", intervention_rows)
    write_csv("hard_intervention_counterfactuals.csv", counterfactual_rows)
    write_csv("hard_intervention_summaries.csv", summaries)
    metadata = dict(
        synthetic=True, calculation="Exact rational enumeration",
        latent_states=4, mass_per_latent_state="1/4",
        hard_intervention_settings=9, full_joint_laws_equal=True,
        harm_bounds=["0", "1/2"], sampling_uncertainty=False,
        source="Emadi (2026), arXiv:2605.02177v2; Bareinboim et al. (2022)",
        scope="Hard interventions on X and Y; shared latent state across worlds.")
    (OUTPUT / "hard_intervention_summary.json").write_text(
        json.dumps(metadata, indent=2) + "\n")
    print(json.dumps(summaries, indent=2))


if __name__ == "__main__":
    main()
