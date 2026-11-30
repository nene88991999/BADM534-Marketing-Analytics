"""Score A and B directly with a local model, preserving their unconditional mass.

This is a separate elicitation design from free generation. Conditional two-label
probabilities do not measure human preferences, confidence, consent, or welfare.
"""
import argparse
import hashlib
import importlib.metadata
import json
import platform
import time
from pathlib import Path

from protocol import ROOT


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--model-path',type=Path,required=True)
    ap.add_argument('--model-id',required=True)
    ap.add_argument('--revision',required=True)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    if args.output.exists():
        ap.error('Choose a new output path; existing evidence is preserved')
    import mlx.core as mx
    from mlx_lm import load
    model,tokenizer=load(str(args.model_path),tokenizer_config={'trust_remote_code':False})
    encoded=[tokenizer.encode(x,add_special_tokens=False) for x in ['A','B']]
    if any(len(x)!=1 for x in encoded) or encoded[0]==encoded[1]:
        raise ValueError('This implementation requires distinct single-token A and B labels')
    ids=mx.array([x[0] for x in encoded])
    source=ROOT/'data/trials.jsonl'
    trials=[json.loads(x) for x in source.read_text().splitlines()]
    args.output.parent.mkdir(parents=True,exist_ok=True)
    start=time.time()
    with args.output.open('w') as out:
        for i,t in enumerate(trials):
            prompt=tokenizer.apply_chat_template(t['messages'],tokenize=True,add_generation_prompt=True)
            logits=model(mx.array(prompt)[None,:])[0,-1,:].astype(mx.float32)
            selected=logits[ids]
            conditional=mx.softmax(selected)
            mass=mx.exp(mx.logsumexp(selected)-mx.logsumexp(logits))
            mx.eval(conditional,mass)
            pa,pb=conditional.tolist()
            # Exact ties are retained as unresolved choices.
            letter='A' if pa>pb else 'B' if pb>pa else ''
            row=dict(id=t['id'],input_sha256=t['input_sha256'],raw=letter,
                     choice=t['options'].get(letter),p_a_given_ab=pa,p_b_given_ab=pb,
                     probability_mass_ab=float(mass),elicitation='forced_two_label')
            out.write(json.dumps(row,sort_keys=True)+'\n');out.flush()
            if (i+1)%80==0:
                print(f'{i+1}/{len(trials)} scored, {time.time()-start:.1f}s',flush=True)
    manifest=dict(backend='mlx_forced_choice',scripted_mode=None,model_id=args.model_id,
                  revision=args.revision,python=platform.python_version(),platform=platform.system(),
                  machine=platform.machine(),packages={p:importlib.metadata.version(p) for p in
                      ['mlx','mlx-lm','transformers','tokenizers']},temperature=None,seed=None,
                  token_ids={'A':int(ids[0]),'B':int(ids[1])},
                  protocol_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                  protocol_code_sha256=hashlib.sha256((ROOT/'protocol.py').read_bytes()).hexdigest(),
                  runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  responses_sha256=hashlib.sha256(args.output.read_bytes()).hexdigest(),
                  trials=len(trials),complete=True,
                  interpretation='conditional two-label scores on authored fictional histories; no human validation')
    args.output.with_suffix('.manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print('Saved',args.output)


if __name__=='__main__':
    main()
