"""Publish the allowlisted app to gh-pages with existing GitHub permissions.

Run with --publish after committing source changes. Uses a temporary checkout;
does not change the main working tree or store credentials in a file.
"""
from pathlib import Path
import argparse
import shutil
import subprocess
import tempfile
from build_pages import build, DEST, ROOT

REMOTE = 'https://github.com/nene88991999/BADM534-Marketing-Analytics.git'

def run(args, cwd=ROOT, capture=False):
    return subprocess.run(args, cwd=cwd, check=True, text=True,
                          stdout=subprocess.PIPE if capture else None).stdout

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--publish', action='store_true')
    args = parser.parse_args()
    build()
    if not args.publish:
        print('Build complete. Pass --publish to update the public gh-pages branch.')
        return
    tracked = ['08_Wiki/index.html', '08_Wiki/scanlon',
               'scripts/build_pages.py', 'scripts/publish_pages.py']
    if run(['git', 'status', '--porcelain', '--', *tracked], capture=True).strip():
        raise SystemExit('Commit app source changes before publication.')
    source = run(['git', 'rev-parse', 'HEAD'], capture=True).strip()
    git = ['git', '-c', 'http.version=HTTP/1.1', '-c', 'http.postBuffer=524288000']
    bundled = ROOT / '.publish/bin/gh'
    gh = str(bundled) if bundled.is_file() else shutil.which('gh')
    if gh:
        # Git executes the helper through its shell; quote the fixed executable.
        import shlex
        git += ['-c', 'credential.helper=', '-c', 'credential.https://github.com.helper=',
                '-c', 'credential.https://github.com.helper=!' + shlex.quote(gh) + ' auth git-credential']
    with tempfile.TemporaryDirectory(prefix='pages-release-', dir=ROOT / '.publish') as directory:
        checkout = Path(directory)
        run(['git', 'init', '-q'], cwd=checkout)
        run(['git', 'remote', 'add', 'origin', REMOTE], cwd=checkout)
        heads = run(git + ['ls-remote', '--heads', 'origin', 'gh-pages'], cwd=checkout, capture=True)
        if heads.strip():
            run(git + ['fetch', '-q', '--depth=1', 'origin', 'gh-pages'], cwd=checkout)
            run(['git', 'checkout', '-q', '-b', 'gh-pages', 'FETCH_HEAD'], cwd=checkout)
            run(['git', 'rm', '-r', '-q', '--ignore-unmatch', '.'], cwd=checkout)
        else:
            run(['git', 'checkout', '-q', '--orphan', 'gh-pages'], cwd=checkout)
        for path in DEST.iterdir():
            target = checkout / path.name
            if path.is_dir():
                shutil.copytree(path, target)
            else:
                shutil.copyfile(path, target)
        (checkout / 'source-revision.txt').write_text(source + '\n')
        for key in ('user.name', 'user.email'):
            value = run(['git', 'config', '--get', key], capture=True).strip()
            run(['git', 'config', key, value], cwd=checkout)
        run(['git', 'add', '-A'], cwd=checkout)
        if subprocess.run(['git', 'diff', '--cached', '--quiet'], cwd=checkout).returncode:
            run(['git', 'commit', '-q', '-m', f'Publish course apps from {source[:12]}'], cwd=checkout)
            run(git + ['push', 'origin', 'gh-pages'], cwd=checkout)
        print('Published source revision:', source)

if __name__ == '__main__':
    main()
