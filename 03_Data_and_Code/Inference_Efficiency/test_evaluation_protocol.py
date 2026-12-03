"""Independent checks of evaluation units, roster failures, and grading scope."""
import copy
import json
import unittest

import evaluation_protocol as p


class EvaluationProtocolTests(unittest.TestCase):
    def setUp(self):
        self.rows = [json.loads(s) for s in
                     (p.HERE / "data/evaluation_outputs.jsonl").read_text().splitlines()]
        self.requests = {r["task_id"]: r for r in json.loads(
            (p.HERE / "data/evaluation_requests.json").read_text())}

    def test_full_roster(self):
        p.assess_roster(self.rows, self.requests)
        self.assertEqual(len(self.rows), 24)

    def test_balanced_missing_and_unexpected_sample(self):
        rows = copy.deepcopy(self.rows)
        rows[0]["sample_idx"] = 99
        with self.assertRaises(ValueError):
            p.assess_roster(rows, self.requests)

    def test_duplicate_and_missing(self):
        for rows in (self.rows + [self.rows[0]], self.rows[1:]):
            with self.assertRaises(ValueError):
                p.assess_roster(rows, self.requests)

    def test_rubric_changes_ranking(self):
        scored = [p.score_output(r, self.requests[r["task_id"]]) for r in self.rows]
        counts = {c: tuple(sum(r[f] for r in scored if r["config"] == c)
                           for f in ("format_valid", "eligibility_correct", "resolution_correct"))
                  for c in p.CONFIGS}
        self.assertEqual(counts, {"A": (11, 9, 8), "B": (12, 11, 7)})

    def test_schema_and_action_are_separate(self):
        row = dict(config="X", task_id="r1", sample_idx=0, status="completed",
                   raw_text='{"eligible": true, "refund_cents": 1}', action_completed=True)
        scored = p.score_output(row, self.requests["r1"])
        self.assertTrue(scored["format_valid"])
        self.assertTrue(scored["eligibility_correct"])
        self.assertFalse(scored["resolution_correct"])
        row["raw_text"] = '{"eligible": true, "refund_cents": true}'
        self.assertFalse(p.score_output(row, self.requests["r1"])["format_valid"])

    def test_task_weights(self):
        rows = [dict(task_id="x", correct=True), dict(task_id="x", correct=True),
                dict(task_id="y", correct=False)]
        self.assertEqual(p.accuracy(rows, "correct"), (0.5, 2 / 3))

    def test_accounting_and_boundary(self):
        self.assertEqual(p.benchmark_rate(20, 3, 0.75), 65)
        self.assertEqual(p.benchmark_rate(20, 3, 0.5), 50)
        self.assertEqual(p.benchmark_rate(20, 3, 0), 20)
        with self.assertRaises(ValueError):
            p.benchmark_rate(20, 3, 1.1)


if __name__ == "__main__":
    unittest.main()
