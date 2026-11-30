"""Check frozen source hashes; optionally restore missing remote source files.

Existing files are never silently replaced. A changed upstream response is saved
nowhere and reported as a mismatch. Course transcriptions are versioned in Git.
"""
import argparse
import hashlib
import json
import time
from urllib.request import Request, urlopen
from common import HERE


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch-missing', action='store_true')
    args = parser.parse_args()
    records = json.loads((HERE / 'source_manifest.json').read_text())['sources']
    for record in records:
        path = HERE / record['path']
        if not path.is_file() and args.fetch_missing and record['url']:
            request = Request(record['url'], headers={
                'User-Agent': 'Mozilla/5.0 (compatible; educational research)'})
            with urlopen(request, timeout=90) as response:
                content = response.read()
            digest = hashlib.sha256(content).hexdigest()
            if digest != record['sha256']:
                raise ValueError('Upstream content changed; restore the Git snapshot: ' + record['path'])
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
            time.sleep(.25)
        if not path.is_file():
            raise FileNotFoundError('Restore from Git or use --fetch-missing: ' + record['path'])
        content = path.read_bytes()
        assert len(content) == record['bytes'], record['path']
        assert hashlib.sha256(content).hexdigest() == record['sha256'], record['path']
    print('Verified', len(records), 'frozen source and transcription files.')


if __name__ == '__main__':
    main()
