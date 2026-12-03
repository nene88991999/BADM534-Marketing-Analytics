"""Score fixed synthetic responses; no generation, model calls, or upstream code."""
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONFIGS = ("A", "B")
SAMPLES = range(3)


def assess_roster(rows, requests):
    """Require exactly one output for every configuration, task, and sample."""
    keys = [(r["config"], r["task_id"], r["sample_idx"]) for r in rows]
    expected = {(c, t, s) for c in CONFIGS for t in requests for s in SAMPLES}
    if len(keys) != len(set(keys)):
        raise ValueError("Duplicate output key")
    if set(keys) != expected:
        raise ValueError("Missing or unexpected output key")


def score_output(row, request):
    """Evaluate format, eligibility, and a correctly completed refund decision."""
    value = None
    try:
        value = json.loads(row["raw_text"])
    except (ValueError, TypeError):
        pass
    format_valid = (
        row["status"] == "completed"
        and isinstance(value, dict)
        and set(value) == {"eligible", "refund_cents"}
        and type(value["eligible"]) is bool
        and type(value["refund_cents"]) is int
        and value["refund_cents"] >= 0
    )
    expected = request["unused"] and request["days_since_purchase"] <= 30
    refund = request["price_cents"] if expected else 0
    eligibility_correct = format_valid and value["eligible"] == expected
    resolution_correct = (
        eligibility_correct
        and value["refund_cents"] == refund
        and row["action_completed"] is True
    )
    return dict(row, format_valid=format_valid,
                eligibility_correct=eligibility_correct,
                resolution_correct=resolution_correct)


def accuracy(rows, field):
    """Return equal-task accuracy and equal-rollout accuracy separately."""
    groups = defaultdict(list)
    for row in rows:
        groups[row["task_id"]].append(int(row[field]))
    if not rows:
        raise ValueError("Empty evaluation")
    task_mean = sum(sum(v) / len(v) for v in groups.values()) / len(groups)
    rollout_mean = sum(row[field] for row in rows) / len(rows)
    return task_mean, rollout_mean


def benchmark_rate(steps_per_second, draft_length, acceptance_fraction):
    """Sensitivity under the published fixed-draft accounting convention."""
    if steps_per_second < 0 or draft_length < 0 or not 0 <= acceptance_fraction <= 1:
        raise ValueError("Invalid accounting input")
    return steps_per_second * (1 + draft_length * acceptance_fraction)


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]),
                               lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    raw_path = HERE / "data/evaluation_outputs.jsonl"
    raw_bytes = raw_path.read_bytes()
    rows = [json.loads(line) for line in raw_bytes.decode().splitlines()]
    requests = {r["task_id"]: r for r in json.loads(
        (HERE / "data/evaluation_requests.json").read_text())}
    assess_roster(rows, requests)
    scored = [score_output(r, requests[r["task_id"]]) for r in rows]
    summaries = []
    for config in CONFIGS:
        subset = [r for r in scored if r["config"] == config]
        result = dict(config=config, tasks=len(requests), rollouts=len(subset),
                      format_valid=sum(r["format_valid"] for r in subset))
        for field in ("eligibility_correct", "resolution_correct"):
            task_mean, rollout_mean = accuracy(subset, field)
            result[field] = sum(r[field] for r in subset)
            result[field + "_task_mean"] = task_mean
            result[field + "_rollout_mean"] = rollout_mean
        result["tasks_with_any_correct_answer"] = len(
            {r["task_id"] for r in subset if r["eligibility_correct"]})
        summaries.append(result)
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    write_csv(out / "protocol_summary.csv", summaries)
    (out / "protocol_scored.jsonl").write_text(
        "".join(json.dumps(r, sort_keys=True) + "\n" for r in scored))
    scenarios = [dict(steps_per_second=20, draft_length=3,
                      assumed_acceptance=a,
                      estimated_tokens_per_second=benchmark_rate(20, 3, a))
                 for a in (0.50, 0.75)]
    write_csv(out / "acceptance_sensitivity.csv", scenarios)
    metadata = dict(
        data_status="Authored synthetic responses and action receipts; imposed timing inputs",
        raw_sha256=hashlib.sha256(raw_bytes).hexdigest(),
        coverage_complete=True, tasks_per_config=len(requests), samples_per_task=len(SAMPLES),
        request_sha256=hashlib.sha256((HERE / "data/evaluation_requests.json").read_bytes()).hexdigest(),
        config_sha256=hashlib.sha256((HERE / "data/evaluation_config.json").read_bytes()).hexdigest(),
        scorer_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        rubric_versions=["eligibility-v1", "resolution-v1"],
        upstream_executed=False, model_calls=0,
        score_interpretation="Descriptive scores on four disclosed tasks; no population interval",
    )
    (out / "protocol_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    assert raw_path.read_bytes() == raw_bytes
    print(json.dumps(dict(summaries=summaries, scenarios=scenarios), indent=2))


if __name__ == "__main__":
    main()
