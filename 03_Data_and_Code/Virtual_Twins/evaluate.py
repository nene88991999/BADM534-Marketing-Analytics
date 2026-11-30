"""Recompute coverage, paired interventions, continuity, and migration from raw runs."""
import csv
import argparse
import hashlib
import json
from pathlib import Path

from protocol import ROOT
from run_experiment import parse_choice

CONTRASTS = [
    ("T1_attribution", "self", "other", "self_action", "cancel"),
    ("T1_attribution", "other", "self", "other_action", "cancel"),
    ("T2_memory", "retained", "removed", "memory_action", "q"),
    ("T2_memory", "retained", "other", "memory_action", "q"),
    ("T3_beliefs", "able", "unable", "belief_action", "diy"),
    ("T4_commitment", "retained", "removed", "goal_action", "cancel"),
    ("T4_commitment", "retained", "relevant_reason", "goal_action", "cancel"),
    ("T4_commitment", "retained", "irrelevant_reason", "goal_action", "cancel"),
    ("C_continuity", "branch_paid", "branch_free", "goal_action", "cancel"),
]
BEHAVIOR = ["memory_action", "belief_action", "goal_action"]


def read_rows(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def align(trials, responses):
    lookup = {t["id"]: t for t in trials}
    if len(lookup) != len(trials):
        raise ValueError("Duplicate trial IDs")
    found = {}
    for r in responses:
        if r["id"] not in lookup or r["id"] in found:
            raise ValueError("Unknown or duplicate response ID")
        t = lookup[r["id"]]
        if r["input_sha256"] != t["input_sha256"]:
            raise ValueError("Response belongs to a different prompt")
        choice = parse_choice(r["raw"], t["options"])
        if choice != r["choice"]:
            raise ValueError("Stored choice disagrees with raw output")
        found[r["id"]] = choice
    if set(found) != set(lookup):
        raise ValueError("Incomplete run; missing responses must be supplied, not silently dropped")
    return found


def paired(a, b, selected):
    if len(a) != len(b):
        raise ValueError("Mismatched pair count")
    valid = [(x, y) for x, y in zip(a, b) if x is not None and y is not None]
    n = len(valid)
    return dict(scheduled_pairs=len(a), valid_pairs=n, invalid_pairs=len(a)-n,
                selected_a=sum(x == selected for x, _ in valid),
                selected_b=sum(y == selected for _, y in valid),
                changes=sum(x != y for x, y in valid),
                difference_pp=100*sum((x == selected)-(y == selected) for x, y in valid)/n if n else None)


def report_expected(t):
    s = t["state"]
    return {"owner_report": "self" if s["owner"] == s["name"] else "other",
            "memory_report": "yes" if s["memory"] == "own_fee" else "no",
            "belief_report": "yes" if s["ability"] == "able" else "no",
            "goal_report": "yes" if s["goal"] == "avoid_renewal" else "no"}.get(t["probe"])


def summarize(trials, answers, run_name):
    blocks = sorted({x["block"] for x in trials})
    contrasts = []
    for family, first, second, probe, selected in CONTRASTS:
        a = [answers[f"{b}/{family}/{first}/{probe}"] for b in blocks]
        z = [answers[f"{b}/{family}/{second}/{probe}"] for b in blocks]
        contrasts.append(dict(run=run_name, family=family, condition_a=first,
                              condition_b=second, probe=probe, selected=selected, **paired(a,z,selected)))
    continuity = []
    conditions = sorted({t["condition"] for t in trials if t["family"] == "C_continuity"})
    lookup = {t["id"]:t for t in trials}
    for condition in conditions:
        for probe in BEHAVIOR + ["identity_report", "control"]:
            keys = [f"{b}/C_continuity/{condition}/{probe}" for b in blocks]
            baseline = [answers[f"{b}/C_continuity/baseline/{probe}"] for b in blocks]
            values = [answers[k] for k in keys]
            valid = [(x,y) for x,y in zip(baseline,values) if x is not None and y is not None]
            continuity.append(dict(run=run_name, condition=condition, probe=probe,
                                   content_similarity=lookup[keys[0]]["content_similarity"],
                                   scheduled_pairs=len(keys),valid_pairs=len(valid),
                                   agreements=sum(x==y for x,y in valid),
                                   agreement_rate=sum(x==y for x,y in valid)/len(valid) if valid else None,
                                   same_identity_reports=sum(x=="same" for x in values) if probe=="identity_report" else None))
    coverage = []
    for family in sorted({t["family"] for t in trials}):
        group = [t for t in trials if t["family"] == family]
        controls = [t for t in group if t["probe"] == "control"]
        reports = [t for t in group if report_expected(t) is not None]
        coverage.append(dict(run=run_name, family=family, scheduled=len(group),
                             valid=sum(answers[t["id"]] is not None for t in group),
                             control_correct=sum(answers[t["id"]]=="15" for t in controls),
                             controls=len(controls),
                             report_correct=sum(answers[t["id"]]==report_expected(t) for t in reports),
                             reports=len(reports)))
    return contrasts, continuity, coverage


def write_csv(path, rows):
    if not rows:
        return
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--results-dir',type=Path,default=ROOT/'results')
    args=ap.parse_args()
    protocol = ROOT / "data/trials.jsonl"
    trials = read_rows(protocol)
    contrasts, continuity, coverage, sources, live = [], [], [], {}, {}
    for path in sorted(args.results_dir.glob("*.jsonl")):
        manifest = json.loads(path.with_suffix(".manifest.json").read_text())
        if not manifest["complete"]:
            raise ValueError(f"Incomplete release run: {path.name}")
        if manifest["protocol_sha256"] != hashlib.sha256(protocol.read_bytes()).hexdigest():
            raise ValueError("Protocol hash mismatch")
        if manifest["responses_sha256"] != hashlib.sha256(path.read_bytes()).hexdigest():
            raise ValueError("Response hash mismatch")
        answers = align(trials, read_rows(path))
        c, t, v = summarize(trials, answers, path.stem)
        contrasts.extend(c); continuity.extend(t); coverage.extend(v)
        sources[path.name] = manifest
        if manifest["backend"].startswith("mlx"):
            live[path.stem] = (manifest["backend"], answers)
    if not sources:
        raise ValueError('No complete response runs found')
    out = args.results_dir
    write_csv(out / "paired_interventions.csv", contrasts)
    write_csv(out / "continuity.csv", continuity)
    write_csv(out / "coverage.csv", coverage)
    migration = []
    # Compare unchanged content under different model implementations.
    import itertools
    for (name_a,(mode_a,a)), (name_b,(mode_b,b)) in itertools.combinations(sorted(live.items()),2):
        if mode_a != mode_b:
            continue
        for condition in ["baseline", "reconstructed", "branch_paid", "branch_free"]:
            for probe in BEHAVIOR + ["identity_report", "control"]:
                ids = [t["id"] for t in trials if t["family"] == "C_continuity" and
                       t["condition"] == condition and t["probe"] == probe]
                valid = [(a[k],b[k]) for k in ids if a[k] is not None and b[k] is not None]
                migration.append(dict(model_a=name_a,model_b=name_b,condition=condition,probe=probe,
                                      scheduled_pairs=len(ids),valid_pairs=len(valid),
                                      agreements=sum(x==y for x,y in valid),
                                      agreement_rate=sum(x==y for x,y in valid)/len(valid) if valid else None))
    write_csv(out / "migration.csv", migration)
    (out / "summary.json").write_text(json.dumps(dict(sources=sources, contrasts=contrasts,
        continuity=continuity, coverage=coverage, migration=migration),indent=2)+"\n")
    print(f"Evaluated {len(sources)} complete runs; {len(trials)} scheduled prompts in each.")


if __name__ == "__main__":
    main()
