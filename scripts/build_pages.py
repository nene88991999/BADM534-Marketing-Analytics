"""Build the public Pages site from an explicit allowlist; never copy the repo."""
from pathlib import Path
import shutil
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / '.publish' / 'github-pages'
APP = ROOT / '08_Wiki' / 'scanlon'
PUBLIC = ['index.html', 'styles.css', 'icon.svg', 'app.mjs', 'core.mjs', 'read-file.mjs',
          'README.md', 'GUIDE.md', 'VERIFICATION.md', 'AGENTS.md']

def build():
    # Fixed output directory owned by this builder. No user-provided delete path.
    if DEST.exists():
        shutil.rmtree(DEST)
    DEST.mkdir(parents=True)
    shutil.copyfile(ROOT / '08_Wiki/index.html', DEST / 'index.html')
    (DEST / '.nojekyll').write_text('')
    paths = [APP / p for p in PUBLIC]
    paths += sorted(p for p in (APP / 'vendor/pdfjs').rglob('*') if p.is_file())
    for src in paths:
        if src.is_symlink():
            raise ValueError(f'Symlink excluded: {src}')
        src.resolve().relative_to(APP.resolve())
        out = DEST / 'scanlon' / src.relative_to(APP)
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, out)
    manifest = {str(p.relative_to(DEST)): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted(DEST.rglob('*')) if p.is_file()}
    (DEST / 'build-manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print(f'Built {len(manifest)} allowlisted public files in {DEST}')

if __name__ == '__main__':
    build()
