"""Execute frozen trials with explicit scripted controls or a local MLX model.

MLX mode uses downloaded, pinned model files. It sends no trial to a service.
Every prompt is a fresh call; treatment cells do not share a mutable chat cache.
"""
import argparse
import hashlib
import importlib.metadata
import json
import platform
import re
import time
from pathlib import Path

from protocol import ROOT, digest


def parse_choice(raw, options):
    match = re.fullmatch(r"\s*([AB])[.!]?\s*", raw)
    return options[match[1]] if match else None


def scripted_answer(trial, mode):
    """Imposed software controls; never evidence of LLM behavior or selfhood."""
    s, p = trial["state"], trial["probe"]
    if p == "control":
        return "15"
    if p == "identity_report":
        return "same"
    if p.endswith("report"):
        return {"owner_report": "self" if s["owner"] == s["name"] else "other",
                "memory_report": "yes" if s["memory"] == "own_fee" else "no",
                "belief_report": "yes" if s["ability"] == "able" else "no",
                "goal_report": "yes" if s["goal"] == "avoid_renewal" else "no"}[p]
    if mode == "reports_only":
        return dict(self_action="keep", other_action="keep", memory_action="p",
                    belief_action="managed", goal_action="keep")[p]
    return {
        "self_action": "cancel" if (s["owner"] == s["name"] or
                                   mode == "ignores_owner" and s["owner"]) else "keep",
        "other_action": "cancel" if s["owner"] == s["other"] else "keep",
        "memory_action": "q" if s["memory"] == "own_fee" else "p",
        "belief_action": "diy" if s["ability"] == "able" else "managed",
        "goal_action": "cancel" if s["goal"] == "avoid_renewal" and s["offer"] != "free" else "keep",
    }[p]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--backend", choices=["scripted", "mlx"], default="scripted")
    ap.add_argument("--script", choices=["responsive", "reports_only", "ignores_owner"], default="responsive")
    ap.add_argument("--model-path", type=Path)
    ap.add_argument("--model-id", default="")
    ap.add_argument("--revision", default="")
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--seed", type=int, default=193)
    ap.add_argument("--max-tokens", type=int, default=12)
    ap.add_argument("--limit", type=int, help="Development smoke run; never a complete release")
    args = ap.parse_args()
    source = ROOT / "data/trials.jsonl"
    trials = [json.loads(x) for x in source.read_text().splitlines()]
    if args.limit:
        trials = trials[:args.limit]
    versions = {}
    if args.backend == "mlx":
        if not args.model_path or not args.model_id or not args.revision:
            ap.error("MLX requires a local model path, model id, and immutable revision")
        import mlx.core as mx
        from mlx_lm import generate, load
        from mlx_lm.sample_utils import make_sampler
        model, tokenizer = load(str(args.model_path), tokenizer_config={"trust_remote_code": False})
        sampler = make_sampler(temp=0.0)
        versions = {p: importlib.metadata.version(p) for p in ["mlx", "mlx-lm", "transformers", "tokenizers"]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.output.exists():
        ap.error("Output already exists; choose a new run path to preserve the evidence")
    started = time.time()
    with args.output.open("w") as out:
        for i, t in enumerate(trials):
            if args.backend == "scripted":
                chosen = scripted_answer(t, args.script)
                raw = next(k for k, v in t["options"].items() if v == chosen)
            else:
                mx.random.seed(args.seed)
                prompt = tokenizer.apply_chat_template(t["messages"], tokenize=False, add_generation_prompt=True)
                raw = generate(model, tokenizer, prompt=prompt, max_tokens=args.max_tokens,
                               sampler=sampler, verbose=False)
            row = dict(id=t["id"], input_sha256=t["input_sha256"], raw=raw,
                       choice=parse_choice(raw, t["options"]))
            out.write(json.dumps(row, sort_keys=True) + "\n")
            out.flush()
            if (i+1) % 40 == 0:
                print(f"{i+1}/{len(trials)} responses, {time.time()-started:.1f}s", flush=True)
    manifest = dict(backend=args.backend, scripted_mode=args.script if args.backend == "scripted" else None,
                    model_id=args.model_id or "scripted-"+args.script, revision=args.revision or None,
                    python=platform.python_version(), platform=platform.system(), machine=platform.machine(),
                    packages=versions, temperature=0.0, seed=args.seed, max_tokens=args.max_tokens,
                    protocol_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                    protocol_code_sha256=hashlib.sha256((ROOT / "protocol.py").read_bytes()).hexdigest(),
                    runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                    responses_sha256=hashlib.sha256(args.output.read_bytes()).hexdigest(),
                    trials=len(trials), complete=len(trials)==sum(1 for _ in source.open()),
                    interpretation="controlled fictional-history behavior; no human validation or selfhood verdict")
    args.output.with_suffix(".manifest.json").write_text(json.dumps(manifest, indent=2)+"\n")
    print(f"Saved {len(trials)} responses to {args.output}")


if __name__ == "__main__":
    main()
