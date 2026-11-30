"""Reproduce the utility-call case; optionally assess locally cached passages."""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

from analyze import load_inputs, write_csv
from collect import PATTERNS, extract, features, retrieve

HERE = Path(__file__).resolve().parent


def normalize(text):
    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))


def passage_rows(pages, rule):
    """Return overlapping three-sentence windows, without inferring direction."""
    rows = []
    for page_number, page in enumerate(pages, 1):
        sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z])", page)
        for i in range(len(sentences)):
            text = " ".join(sentences[max(0, i - 1):i + 2])
            tags = {k for k, pattern in PATTERNS.items()
                    if re.search(pattern, text, re.I)}
            if rule == "recovery_and_bill":
                selected = {"recovery", "bill"} <= tags
            elif rule == "institutional_context":
                supply = re.search(r"\b(capacity|auction|supply|pass(?:ed)?\s+through)\b",
                                   text, re.I)
                selected = ("bill" in tags and
                            (bool(tags & {"investment", "recovery"}) or bool(supply)))
            else:
                raise ValueError("Unknown retrieval rule")
            if selected:
                rows.append({"page": page_number, "sentence": i + 1,
                             "context": text})
    return rows


def assess_local_corpus(sources, snapshot):
    """Verify frozen bytes, recompute features, and retain full windows locally."""
    anchors = json.loads((HERE / "data/excerpts.json").read_text())
    frozen = {r["source_id"]: r for r in snapshot}
    rows = []
    cache = HERE / ".cache"
    for source_id, source in sources.items():
        if frozen[source_id]["status"] != "ok":
            continue
        raw, receipt = retrieve(source, cache, download=False)
        if receipt["sha256"] != frozen[source_id]["sha256"]:
            raise ValueError("Source differs from the teaching snapshot: " + source_id)
        pages = extract(raw, source)
        current = features(pages)
        if any(current[k] != frozen[source_id][k] for k in current):
            raise ValueError("Extraction differs from the teaching snapshot")
        selected_anchors = [a for a in anchors if a["source_id"] == source_id]
        for rule in ["recovery_and_bill", "institutional_context"]:
            windows = passage_rows(pages, rule)
            # A known excerpt is a positive retrieval target, not a complete gold standard.
            hits = sum(any(normalize(a["text"]) in normalize(w["context"])
                           for w in windows) for a in selected_anchors)
            rows.append({"source_id": source_id, "rule": rule,
                         "candidate_windows": len(windows),
                         "known_excerpts": len(selected_anchors),
                         "known_excerpts_found": hits,
                         "source_sha256": receipt["sha256"]})
            (cache / f"{source_id}.{rule}.json").write_text(
                json.dumps(windows, indent=2) + "\n")
    (cache / "case_retrieval.json").write_text(json.dumps(rows, indent=2) + "\n")
    return rows


def normalized_terms(retrieval):
    rows = []
    for source in retrieval:
        observed = source["status"] == "ok"
        for term in PATTERNS:
            words = source.get("words") if observed else None
            count = source.get(term) if observed else None
            rows.append({"source_id": source["source_id"], "term": term,
                         "words": words, "matches": count,
                         "matches_per_1000_words": round(1000 * count / words, 3)
                         if observed and words else None})
    return rows


def source_matrix(sources, claims):
    rows = []
    for source_id, source in sources.items():
        selected = [c for c in claims if c["source_id"] == source_id]
        rows.append({"source_id": source_id, "issuer": source["issuer"],
                     "date": source["date"], "claims": len(selected),
                     "stages": "; ".join(sorted({c["stage"] for c in selected})),
                     "increase_claims": sum(c["direction"] == "increase" for c in selected),
                     "offset_claims": sum(c["direction"] == "offset" for c in selected),
                     "realized_household_bill_records": 0,
                     "data_center_causal_share_estimated": False})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local-corpus", action="store_true",
                        help="Require the frozen local cache; never download automatically")
    args = parser.parse_args()
    sources, claims, retrieval = load_inputs()
    reviewed = json.loads((HERE / "data/case_retrieval_snapshot.json").read_text())
    if args.local_corpus:
        actual = assess_local_corpus(sources, retrieval)
        if actual != reviewed:
            raise ValueError("Passage assessment changed; review before replacing the snapshot")
    out = HERE / "results/case"
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out / "normalized_terms.csv", normalized_terms(retrieval))
    write_csv(out / "source_matrix.csv", source_matrix(sources, claims))
    write_csv(out / "retrieval_comparison.csv", reviewed)
    families = Counter(s["issuer"] for s in sources.values())
    summary = {"documents": len(sources), "issuer_families": len(families),
               "calls": sum(s["kind"] == "earnings_call" for s in sources.values()),
               "coded_claims": len(claims), "downloaded_documents": sum(
                   s["status"] == "ok" for s in retrieval),
               "after_2025_documents": sum(s["date"] > "2025-12-31" for s in sources.values()),
               "independent_human_coders": 0, "rules": {}}
    for rule in sorted({r["rule"] for r in reviewed}):
        subset = [r for r in reviewed if r["rule"] == rule]
        summary["rules"][rule] = {k: sum(r[k] for r in subset) for k in
                                  ["candidate_windows", "known_excerpts", "known_excerpts_found"]}
    summary["interpretation"] = (
        "Overlapping windows from five selected documents; three known positive excerpts. "
        "No exhaustive relevance labels, population recall, or precision estimate.")
    summary["input_hashes"] = {p: hashlib.sha256((HERE / p).read_bytes()).hexdigest()
        for p in ["sources.json", "data/claims.json", "data/retrieval_snapshot.json",
                  "data/excerpts.json", "data/case_retrieval_snapshot.json"]}
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
