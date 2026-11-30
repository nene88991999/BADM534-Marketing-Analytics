"""Download pinned open model files and verify all published SHA-256 hashes."""
import argparse
import hashlib
import json
from pathlib import Path


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--destination',type=Path,default=Path(__file__).resolve().parent/'.models')
    args=ap.parse_args()
    from huggingface_hub import snapshot_download
    manifest=json.loads(Path(__file__).with_name('model_manifest.json').read_text())
    for entry in manifest:
        folder=args.destination/entry['model_id'].split('/')[-1]
        snapshot_download(entry['model_id'],revision=entry['revision'],local_dir=folder,
                          allow_patterns=list(entry['files']),max_workers=4)
        for name,expected in entry['files'].items():
            p=folder/name
            with p.open('rb') as f:
                checksum=hashlib.file_digest(f,'sha256').hexdigest()
            if checksum!=expected['sha256'] or p.stat().st_size!=expected['bytes']:
                raise ValueError(f'Model artifact mismatch: {name}')
        print('Verified',entry['model_id'],entry['revision'],folder)


if __name__=='__main__':
    main()
