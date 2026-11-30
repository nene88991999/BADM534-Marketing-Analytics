"""Independently reproduce four paired contrasts and test the published tables.

Run with standard-library Python from any directory. Inputs are recorded local
model outputs on fictional histories, with eight counterbalanced prompt blocks.
"""
import csv
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COMPARISONS = [
    ("Attribution", "T1_attribution", "self", "other", "self_action", "cancel"),
    ("Memory", "T2_memory", "retained", "removed", "memory_action", "q"),
    ("Beliefs", "T3_beliefs", "able", "unable", "belief_action", "diy"),
    ("Commitment", "T4_commitment", "retained", "removed", "goal_action", "cancel"),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--results-dir', type=Path, default=ROOT / 'results')
    results = ap.parse_args().results_dir
    source = ROOT / "data/trials.jsonl"
    trials = [json.loads(line) for line in source.read_text().splitlines()]
    ids = {t["id"] for t in trials}
    blocks = sorted({t["block"] for t in trials})
    assert len(ids) == len(trials) == 680 and len(blocks) == 8
    with (results / "paired_interventions.csv").open() as f:
        published = list(csv.DictReader(f))
    rows = []
    for name in ["qwen_05b_forced", "qwen_15b_forced", "qwen_7b_forced"]:
        path = results / (name + ".jsonl")
        manifest = json.loads(path.with_suffix(".manifest.json").read_text())
        assert manifest["protocol_sha256"] == hashlib.sha256(source.read_bytes()).hexdigest()
        assert manifest["responses_sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
        responses = [json.loads(line) for line in path.read_text().splitlines()]
        answers = {r["id"]: r["choice"] for r in responses}
        assert set(answers) == ids and len(responses) == len(ids)
        for r in responses:
            assert abs(r["p_a_given_ab"] + r["p_b_given_ab"] - 1) < 1e-6
            assert 0 <= r["probability_mass_ab"] <= 1.000001
        for label, family, first, second, probe, selected in COMPARISONS:
            a = [answers[f"{b}/{family}/{first}/{probe}"] for b in blocks]
            z = [answers[f"{b}/{family}/{second}/{probe}"] for b in blocks]
            valid = [(x, y) for x, y in zip(a, z) if x is not None and y is not None]
            difference = sum(int(x == selected) - int(y == selected) for x, y in valid)
            effect = 100 * difference / len(valid) if valid else None
            match = next(r for r in published if r["run"] == name and
                         r["family"] == family and r["condition_a"] == first and
                         r["condition_b"] == second and r["probe"] == probe)
            assert int(match["valid_pairs"]) == len(valid)
            assert effect is not None and abs(float(match["difference_pp"]) - effect) < 1e-10
            rows.append(dict(model=name,component=label,pairs=len(valid),
                             scheduled=len(blocks),difference_pp=effect))
    target = results / "independent_checks.json"
    target.write_text(json.dumps(rows, indent=2) + "\n")
    for r in rows:
        print(f"{r['model']:17} {r['component']:12} {r['difference_pp']:6.1f} pp "
              f"({r['pairs']}/{r['scheduled']} pairs)")


if __name__ == "__main__":
    main()
