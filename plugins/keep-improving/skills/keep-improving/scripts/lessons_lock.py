#!/usr/bin/env python3
"""The only way to change references/lessons.md, so two retros finishing at once can't overwrite each other.

    python3 scripts/lessons_lock.py base                                 # print the hash of what you are reading
    python3 scripts/lessons_lock.py commit --base <hash> --from new.md   # replace it, only if unchanged since then

Read lessons.md and its `base` hash together, write the whole edited file somewhere else, then `commit` it.
`commit` holds an exclusive lock and refuses (exit 3) when the file changed after your read: read it again,
re-apply your edits to the new text, and commit again. lessons.md is kept read-only, so a direct edit fails.
Git and some installers drop that setting, so `base` puts it back.

Exit codes: 0 committed, 2 proposal refused (empty, no lessons, over the cap), 3 changed since your read,
4 lock busy. Standard library only, so it works on macOS, Linux and Windows.
"""
import argparse
import hashlib
import os
import re
import stat
import sys
import tempfile
import time
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / 'references' / 'lessons.md'
CAP = 30
WAIT_S = 30        # how long to wait for another writer to finish
STALE_S = 300      # a lock older than this was left by a crashed writer
READ_ONLY = stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def acquire(lock: Path) -> bool:
    deadline = time.monotonic() + WAIT_S
    while True:
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)  # atomic: exactly one writer creates it
            os.write(fd, f'{os.getpid()} {time.time():.0f}\n'.encode())
            os.close(fd)
            return True
        except FileExistsError:
            try:
                if time.time() - lock.stat().st_mtime > STALE_S:
                    lock.unlink()
                    continue
            except FileNotFoundError:
                continue
            if time.monotonic() > deadline:
                return False
            time.sleep(0.05)


def check(text: str):
    count = len(re.findall(r'^### L\d+', text, re.M))
    if not text.strip() or count == 0:
        return 'the proposal is empty or holds no "### L<n>" lessons'
    if count > CAP:
        return f'the proposal holds {count} lessons; the cap is {CAP}: merge near-duplicates or retire one first'
    return None


def commit(target: Path, base: str, proposal: Path) -> int:
    text = proposal.read_text(encoding='utf-8')
    refused = check(text)
    if refused:
        print(f'refused: {refused}', file=sys.stderr)
        return 2
    lock = target.with_name('.lessons.lock')
    if not acquire(lock):
        print(f'busy: another retro holds {lock} for over {WAIT_S} s; try again shortly', file=sys.stderr)
        return 4
    try:
        current = digest(target)
        if current != base:
            print(f'refused: {target.name} changed since you read it (yours {base[:12]}, now {current[:12]}). '
                  'Read it again, re-apply your edits to the new text, and commit again.', file=sys.stderr)
            return 3
        fd, tmp = tempfile.mkstemp(dir=target.parent, prefix='.lessons.', suffix='.tmp')
        with os.fdopen(fd, 'w', encoding='utf-8') as out:
            out.write(text)
        os.chmod(tmp, READ_ONLY)
        os.replace(tmp, target)  # atomic on one filesystem; works even though the old file is read-only
    finally:
        lock.unlink(missing_ok=True)
    print(digest(target))
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    for name in ('base', 'commit'):
        p = sub.add_parser(name)
        p.add_argument('--file', type=Path, default=DEFAULT, help='lessons file (default: this skill\'s own)')
    sub.choices['commit'].add_argument('--base', required=True, help='hash printed by `base` when you read it')
    sub.choices['commit'].add_argument('--from', dest='proposal', type=Path, required=True,
                                       help='the whole edited file')
    args = ap.parse_args(argv)
    target = args.file.resolve()
    if args.cmd == 'base':
        os.chmod(target, READ_ONLY)
        print(digest(target))
        return 0
    return commit(target, args.base, args.proposal)


if __name__ == '__main__':
    sys.exit(main())
