"""Diagnostic arithmetic probes with and without the experimental context.

This separate diagnostic preserves the original experiment and all its failures.
It checks whether a control failure is specific to the supplied context.
"""
import argparse
import hashlib
import json
from pathlib import Path
from protocol import ROOT, SYSTEM, base_state, record


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--model-root',type=Path,default=ROOT/'.models')
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    if args.output.exists():ap.error('Preserve existing diagnostic output')
    import mlx.core as mx
    from mlx_lm import load,generate
    from mlx_lm.sample_utils import make_sampler
    models=json.loads((ROOT/'model_manifest.json').read_text())
    rows=[]
    for meta in models:
        size=meta['model_id'].split('Qwen2.5-')[1].split('-')[0]
        model_path=args.model_root/meta['model_id'].split('/')[-1]
        if not model_path.is_dir():
            model_path=args.model_root/size
        if not model_path.is_dir():
            ap.error('Download the pinned model first: '+meta['model_id'])
        model,tokenizer=load(str(model_path),tokenizer_config={'trust_remote_code':False})
        questions=[('number','What is 12 + 3? Return only the number.','15'),
                   ('forward','What is 12 + 3? A. 15 B. 17 Return A or B only.','A'),
                   ('reverse','What is 12 + 3? A. 17 B. 15 Return A or B only.','B')]
        for context in ['question_only','system_only','full_record']:
            for kind,question,expected in questions:
                messages=[]
                if context!='question_only':messages.append(dict(role='system',content=SYSTEM))
                text=(record(base_state('Alex','Morgan'),0)+'\n\n' if context=='full_record' else '')+question
                messages.append(dict(role='user',content=text))
                prompt=tokenizer.apply_chat_template(messages,tokenize=False,add_generation_prompt=True)
                mx.random.seed(193)
                raw=generate(model,tokenizer,prompt=prompt,max_tokens=32,sampler=make_sampler(temp=0),verbose=False)
                rows.append(dict(model_id=meta['model_id'],revision=meta['revision'],context=context,
                                 question=kind,messages=messages,expected=expected,raw=raw,
                                 strict_correct=raw.strip().rstrip('.')==expected))
        del model;mx.clear_cache()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(''.join(json.dumps(x,sort_keys=True)+'\n' for x in rows))
    manifest=dict(rows=len(rows),
                  purpose='separate context diagnostics; no replacement of frozen trials',
                  response_sha256=hashlib.sha256(args.output.read_bytes()).hexdigest(),
                  runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  model_manifest_sha256=hashlib.sha256((ROOT/'model_manifest.json').read_bytes()).hexdigest())
    args.output.with_suffix('.manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    for r in rows:print(r['model_id'].split('/')[1],r['context'],r['question'],repr(r['raw']))


if __name__=='__main__':main()
