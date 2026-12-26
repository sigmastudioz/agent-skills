#!/usr/bin/env python3
"""Read-only state of a git release line against its trunk, for a release coordinator.

Prints both directions (trunk..release and release..candidate), whether the release-only commits carry
any content that trunk lacks, what a fast-forward to the candidate would ship, and whether the release
line moved since the head the coordinator last recorded. It never writes refs, the index or the working
tree; --fetch only updates remote-tracking refs. Standard library only; needs git 2.38+ for merge-tree.

Usage:
  python3 release_state.py --trunk origin/main --release origin/production [--candidate REV]
                           [--expect-release SHA] [--repo DIR] [--fetch] [--json]
"""
import argparse
import json
import re
import subprocess
import sys


def git(repo, *args, check=True):
    out = subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True,
                         encoding='utf-8', errors='replace')
    if check and out.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed: {out.stderr.strip()}")
    return out


def rev(repo, name):
    return git(repo, 'rev-parse', '--verify', f'{name}^{{commit}}').stdout.strip()


def commits(repo, base, tip, first_parent=False):
    # NUL-separated fields and records: a subject or author name cannot contain NUL, so text in a
    # commit (tabs, line separators) can never split one commit into two rows.
    args = ['log', '-z', '--format=%H%x00%an%x00%cI%x00%s']
    if first_parent:
        args.append('--first-parent')
    fields = git(repo, *args, f'{base}..{tip}').stdout.split('\0')
    if fields and fields[-1] == '':
        fields.pop()
    if len(fields) % 4:
        raise SystemExit('git log output did not parse into whole commits')
    rows = []
    for i in range(0, len(fields), 4):
        sha, author, when, subject = fields[i:i + 4]
        if not re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', sha):
            raise SystemExit(f'git log gave an unexpected commit id: {sha!r}')
        rows.append({'sha': sha[:12], 'author': plain(author), 'committed': when, 'subject': plain(subject)})
    return rows


def plain(text):
    """Show control and line-separator characters as escapes, so commit text prints as one line."""
    return CONTROL.sub(lambda m: f'\\u{ord(m.group()):04x}', text)


CONTROL = re.compile('[\x00-\x1f\x7f-\x9f\u2028\u2029]')


def release_only_content(repo, trunk, release):
    """Return 'none' when merging release into trunk changes nothing, 'content' when it would add
    changes, 'conflict' when the two lines conflict."""
    out = git(repo, 'merge-tree', '--write-tree', trunk, release, check=False)
    if out.returncode == 1:
        return 'conflict'
    if out.returncode != 0:
        raise SystemExit(f'git merge-tree failed: {out.stderr.strip()}')
    merged_tree = out.stdout.split()[0]
    trunk_tree = git(repo, 'rev-parse', f'{trunk}^{{tree}}').stdout.strip()
    return 'none' if merged_tree == trunk_tree else 'content'


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('--repo', default='.')
    p.add_argument('--trunk', required=True, help='trunk ref, e.g. origin/main')
    p.add_argument('--release', required=True, help='release line ref, e.g. origin/production')
    p.add_argument('--candidate', help='revision you plan to ship (default: the trunk head)')
    p.add_argument('--expect-release', help='release head recorded in the coordination file')
    p.add_argument('--fetch', action='store_true', help='git fetch --prune first')
    p.add_argument('--json', action='store_true')
    a = p.parse_args(argv)

    if a.fetch:
        git(a.repo, 'fetch', '--prune', '--quiet')
    trunk, release = rev(a.repo, a.trunk), rev(a.repo, a.release)
    candidate = rev(a.repo, a.candidate or a.trunk)
    release_only = commits(a.repo, trunk, release)
    state = {
        'trunk': {'ref': a.trunk, 'sha': trunk[:12]},
        'release': {'ref': a.release, 'sha': release[:12]},
        'candidate': candidate[:12],
        'release_only_commits': release_only,
        'release_only_content': release_only_content(a.repo, trunk, release) if release_only else 'none',
        'would_ship': commits(a.repo, release, candidate, first_parent=True),
        'fast_forward_possible': git(a.repo, 'merge-base', '--is-ancestor', release, candidate,
                                     check=False).returncode == 0,
    }
    if a.expect_release:
        expected = rev(a.repo, a.expect_release)
        state['release_moved'] = expected != release
        if expected != release:
            state['moved_commits'] = commits(a.repo, expected, release)

    if a.json:
        print(json.dumps(state, indent=2))
        return 0
    print(f"trunk    {a.trunk} {state['trunk']['sha']}")
    print(f"release  {a.release} {state['release']['sha']}")
    print(f"release-only commits: {len(release_only)} (content trunk lacks: {state['release_only_content']})")
    for c in release_only:
        print(f"  {c['sha']} {c['committed']} {c['author']}: {c['subject']}")
    print(f"candidate {state['candidate']}: fast-forward {'possible' if state['fast_forward_possible'] else 'NOT possible'}")
    print(f"would ship (first-parent): {len(state['would_ship'])}")
    for c in state['would_ship']:
        print(f"  {c['sha']} {c['subject']}")
    if a.expect_release:
        if state['release_moved']:
            print(f"RELEASE MOVED since recorded {a.expect_release[:12]}:")
            for c in state.get('moved_commits', []):
                print(f"  {c['sha']} {c['committed']} {c['author']}: {c['subject']}")
        else:
            print('release unchanged since recorded head')
    return 0


if __name__ == '__main__':
    sys.exit(main())
