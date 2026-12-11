#!/usr/bin/env python3
"""Publish the sealed (encrypted) paid files to the "books" branch (Anil, 11 Dec 2026).

The books, booklets, sealed explanations and Mains answers made the GitHub Pages upload 1.24 GB (the limit is 1 GB, and
publishing kept timing out), so they are no longer part of the site. build.py writes them to dist/books/; this script
puts every file of dist/books/ on the "books" branch, keeping the files already there (an open page may still ask for an
older file), and pushes it. The app downloads them from BOOKS_URL in build.py (raw.githubusercontent.com, which allows
cross-origin downloads). The files are encrypted, so a public branch is as safe as the public site was.

Run it after the build and BEFORE pushing main (a new booklet must be on the branch before a page links to it):
    python3 tools/books_branch.py            # stage and push; prints how many files were new
    python3 tools/books_branch.py --check    # only report files of dist/books/ missing from the branch
"""
import os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'dist', 'books')
BRANCH = 'books'


def git(*a, inp=None):
    return subprocess.run(['git', *a], cwd=ROOT, input=inp, capture_output=True, text=True, check=True).stdout.strip()


def main():
    check = '--check' in sys.argv
    if not os.path.isdir(SRC): sys.exit('dist/books/ not found: run tools/build.py first')
    subprocess.run(['git', 'fetch', '-q', 'origin', f'{BRANCH}:refs/remotes/origin/{BRANCH}'], cwd=ROOT, capture_output=True)
    try: parent = git('rev-parse', '--verify', '-q', f'refs/remotes/origin/{BRANCH}')
    except subprocess.CalledProcessError: parent = ''
    entries = {}   # name -> blob hash
    if parent:
        for line in git('ls-tree', parent).splitlines():
            meta, name = line.split('\t', 1); entries[name] = meta.split()[2]
    new = [f for f in sorted(os.listdir(SRC)) if os.path.isfile(os.path.join(SRC, f))]
    added = changed = 0
    for f in new:
        h = git('hash-object', '-w', os.path.join(SRC, f))
        if f not in entries: added += 1
        elif entries[f] != h: changed += 1
        entries[f] = h
    print(f'books branch: {len(new)} files in dist/books, {added} new, {changed} changed, {len(entries)} on the branch after this')
    if check:
        sys.exit(1 if added or changed else 0)
    if not (added or changed) and parent:
        print('nothing to push'); return
    tree = git('mktree', inp=''.join(f'100644 blob {h}\t{n}\n' for n, h in sorted(entries.items())))
    msg = f'Sealed paid files: {added} new, {changed} changed'
    commit = git('commit-tree', tree, *(['-p', parent] if parent else []), '-m', msg)
    subprocess.run(['git', '-c', 'push.negotiate=true', 'push', '-q', 'origin', f'{commit}:refs/heads/{BRANCH}'], cwd=ROOT, check=True)
    print(f'pushed {commit[:12]} to {BRANCH}')


if __name__ == '__main__':
    main()
