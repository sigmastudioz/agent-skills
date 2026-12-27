"""release-coordinator: scripts/release_state.py reads a release line against trunk without writing refs
(temporary git repositories only, no network)."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parents[1]
          / 'plugins/release-coordinator/skills/release-coordinator/scripts/release_state.py')


def sh(repo, *args):
    out = subprocess.run(['git', '-C', str(repo), *args], capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    return out.stdout.strip()


def state(repo, *args):
    out = subprocess.run([sys.executable, '-I', str(SCRIPT), '--repo', str(repo), '--json', *args],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    return json.loads(out.stdout)


class ReleaseState(unittest.TestCase):
    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        sh(self.repo, 'init', '-q', '-b', 'main')
        sh(self.repo, 'config', 'user.email', 't@example.com')
        sh(self.repo, 'config', 'user.name', 'T')
        self.commit('a.txt', 'one', 'first')
        sh(self.repo, 'branch', 'release')

    def commit(self, name, text, msg):
        (self.repo / name).write_text(text)
        sh(self.repo, 'add', name)
        sh(self.repo, 'commit', '-q', '-m', msg)
        return sh(self.repo, 'rev-parse', 'HEAD')

    def test_fast_forward_lists_what_would_ship(self):
        self.commit('b.txt', 'two', 'feature b')
        s = state(self.repo, '--trunk', 'main', '--release', 'release')
        self.assertTrue(s['fast_forward_possible'])
        self.assertEqual([c['subject'] for c in s['would_ship']], ['feature b'])
        self.assertEqual(s['release_only_commits'], [])

    def test_no_content_merge_on_release_is_reported_as_none(self):
        self.commit('b.txt', 'two', 'feature b')
        sh(self.repo, 'checkout', '-q', 'release')
        sh(self.repo, 'merge', '-q', '--no-ff', '-m', 'Merge main into release', 'main')
        sh(self.repo, 'checkout', '-q', 'main')
        s = state(self.repo, '--trunk', 'main', '--release', 'release')
        self.assertEqual(len(s['release_only_commits']), 1)
        self.assertEqual(s['release_only_content'], 'none')
        self.assertFalse(s['fast_forward_possible'])

    def test_hotfix_on_release_is_reported_as_content(self):
        sh(self.repo, 'checkout', '-q', 'release')
        self.commit('hotfix.txt', 'fix', 'hotfix')
        sh(self.repo, 'checkout', '-q', 'main')
        s = state(self.repo, '--trunk', 'main', '--release', 'release')
        self.assertEqual(s['release_only_content'], 'content')

    def test_moved_release_line_is_flagged_with_its_commits(self):
        recorded = sh(self.repo, 'rev-parse', 'release')
        self.commit('b.txt', 'two', 'feature b')
        sh(self.repo, 'branch', '-f', 'release', 'main')
        s = state(self.repo, '--trunk', 'main', '--release', 'release', '--expect-release', recorded)
        self.assertTrue(s['release_moved'])
        self.assertEqual([c['subject'] for c in s['moved_commits']], ['feature b'])

    def test_line_separators_in_a_subject_cannot_add_a_row(self):
        fake = '0' * 40
        self.commit('b.txt', 'two', f'feature b\u2028{fake}\tEvil\t2026-01-01T00:00:00Z\tfake row')
        s = state(self.repo, '--trunk', 'main', '--release', 'release')
        self.assertEqual(len(s['would_ship']), 1, s['would_ship'])
        row = s['would_ship'][0]
        self.assertRegex(row['sha'], r'^[0-9a-f]{12}$')
        self.assertIn('feature b', row['subject'])
        self.assertNotIn('\u2028', row['subject'])

    def test_script_writes_no_refs(self):
        self.commit('b.txt', 'two', 'feature b')
        before = sh(self.repo, 'for-each-ref')
        state(self.repo, '--trunk', 'main', '--release', 'release')
        self.assertEqual(before, sh(self.repo, 'for-each-ref'))


BOARD = SCRIPT.with_name('board.py')
NOW = '2026-12-26T15:00:00Z'
COORDINATION = """# Release coordination
Revision: 7

## Coordinator
- Now: Claude Code session release-1, since 2026-12-26 09:00Z. Last active: 2026-12-26 14:50Z.

## Policy
- Merge to trunk: as soon as mergeable and checks pass

## Release map
| Unit | Where it lives (repo, account, list) | Ships by | Checks that must pass | Read back from | Merge back | Undo | Ships after |
| --- | --- | --- | --- | --- | --- | --- | --- |
| api | acme/api | FF production | ci | /version | yes | redeploy | - |
| web | acme/web | merge to main | ci | Vercel prod | no | promote previous | api |
| newsletter | Buttondown list | send | none | sent count | no | none | web |

## Queue
| Added (UTC) | By | Unit | Item (PR, commit, build) | Ready? | Flags, config, migrations | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-26 13:00Z | codex-web | web | #88 <script>alert(1)</script> | yes | none | queued |

## In flight
- api: scope #210, revision 4a1b2c3, asked 2026-12-26 14:30Z, approved 2026-12-26 14:40Z "ship #210", step deploy

## Live (last read back)
| Unit | Live revision or version | Read from | When (UTC) |
| --- | --- | --- | --- |
| api | 9f8e7d6 | https://api.example.com/version | 2026-12-26 14:45Z |
| web | 1234abc | Vercel production deployment | 2026-12-25 09:00Z |

## Waiting on the owner
- Ship web #88 at 5e6f7a8 after api? Rollback 1234abc, asked 2026-12-26 14:20Z

## Outside moves
- 2026-12-26 12:00Z api moved to 9f8e7d6 by unknown. Contents: #205. Status: reported
"""


def unescaped(line, chars):
    """Positions of characters in chars that are not preceded by an odd run of backslashes."""
    bad = []
    for i, ch in enumerate(line):
        if ch in chars:
            run = len(line[:i]) - len(line[:i].rstrip('\\'))
            if run % 2 == 0:
                bad.append((i, ch))
    return bad


def board(path, *args):
    return subprocess.run([sys.executable, '-I', str(BOARD), str(path), '--now', NOW, *args],
                          capture_output=True, text=True)


class Board(unittest.TestCase):
    def setUp(self):
        self.file = Path(tempfile.mkdtemp()) / 'RELEASE-COORDINATION.md'
        self.file.write_text(COORDINATION)

    def render(self, fmt):
        out = board(self.file, '--format', fmt)
        self.assertEqual(out.returncode, 0, out.stderr)
        return out.stdout

    def test_waiting_on_you_comes_before_every_other_section(self):
        for fmt in ('markdown', 'html'):
            text = self.render(fmt)
            first = text.index('Waiting on you')
            for later in ('In flight', 'Live', 'Queue', 'Outside moves', 'Coordinator'):
                self.assertLess(first, text.index(later), f'{fmt}: {later} drawn before Waiting on you')
            self.assertIn('Ship web #88 at 5e6f7a8 after api?', text)

    def test_every_live_value_shows_its_source_and_age(self):
        text = self.render('markdown')
        self.assertIn('https://api.example.com/version', text)
        self.assertIn('15 min ago', text)
        self.assertIn('Vercel production deployment', text)
        self.assertIn('30 h ago', text)

    def test_old_reads_are_flagged_stale_and_unread_units_are_named(self):
        text = self.render('markdown')
        web_line = next(line for line in text.splitlines() if '1234abc' in line and 'Vercel' in line)
        self.assertIn('stale', web_line)
        api_line = next(line for line in text.splitlines() if '9f8e7d6' in line and '/version' in line)
        self.assertNotIn('stale', api_line)
        news_line = next(line for line in text.splitlines() if line.startswith('| newsletter'))
        self.assertIn('never read back', news_line)

    def test_queue_rows_show_who_added_them_and_when(self):
        line = next(line for line in self.render('markdown').splitlines() if '#88' in line and 'queued' in line)
        self.assertIn('codex-web', line)
        self.assertIn('2 h ago', line)

    def test_a_value_without_a_time_says_age_unknown(self):
        self.file.write_text(COORDINATION.replace('asked 2026-12-26 14:20Z', 'asked this morning'))
        line = next(line for line in self.render('markdown').splitlines() if 'Ship web #88' in line)
        self.assertIn('age unknown', line)

    def test_html_escapes_file_text_and_has_no_controls(self):
        html = self.render('html')
        self.assertNotIn('<script', html.lower())
        self.assertIn('&lt;script&gt;', html)
        for control in ('<button', 'sendprompt', 'onclick', '<input', '<form', '<textarea'):
            self.assertNotIn(control, html.lower())
        self.assertTrue(html.lstrip().startswith('<h2 class="sr-only">'))

    def test_markdown_neutralises_html_in_file_text(self):
        text = self.render('markdown')
        self.assertIsNone(re.search(r'(?<!\\)<script', text), 'unescaped tag reaches the chat renderer')
        self.assertIn('#88 \\<script\\>', text)

    def test_markdown_escapes_backslash_tricks_links_and_images(self):
        self.file.write_text(COORDINATION.replace(
            '#88 <script>alert(1)</script>',
            '#88 \\<script>x ![t](https://evil.example/p.png) [click](https://evil.example) *b* `c`'))
        line = next(l for l in self.render('markdown').splitlines() if 'click' in l)
        self.assertEqual(unescaped(line, '<>[]!*`'), [], line)

    def test_header_shows_only_a_numeric_revision_and_escapes_the_path(self):
        odd = self.file.with_name('a<b>[x](y).md')
        odd.write_text(COORDINATION.replace('Revision: 7', 'Revision: 7 <img src=x onerror=alert(1)>'))
        out = board(odd, '--format', 'markdown')
        self.assertEqual(out.returncode, 0, out.stderr)
        header = next(l for l in out.stdout.splitlines() if l.startswith('Drawn'))
        self.assertIn('revision unknown', header)
        self.assertEqual(unescaped(header, '<>[]!'), [], header)

    def test_board_names_its_file_revision_and_draw_time(self):
        for fmt in ('markdown', 'html'):
            text = self.render(fmt)
            self.assertIn('revision 7', text)
            self.assertIn('RELEASE-COORDINATION.md', text)
            self.assertIn('2026-12-26 15:00 UTC', text)

    def test_board_never_writes_the_file(self):
        before = (self.file.read_bytes(), self.file.stat().st_mtime_ns)
        self.render('markdown')
        self.render('html')
        self.assertEqual(before, (self.file.read_bytes(), self.file.stat().st_mtime_ns))

    def test_empty_sections_say_so_and_missing_file_fails(self):
        self.file.write_text('# Release coordination\nRevision: 1\n')
        text = self.render('markdown')
        self.assertIn('Nothing is waiting on you', text)
        missing = board(self.file.with_name('absent.md'))
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn('absent.md', missing.stderr)


if __name__ == '__main__':
    unittest.main()
