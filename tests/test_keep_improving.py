"""keep-improving: lessons.md changes only through scripts/lessons_lock.py, so two retros finishing at once can't
silently overwrite each other (no network, temp files only)."""
import json
import os
import stat
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parents[1] / 'plugins/keep-improving/skills/keep-improving/scripts/lessons_lock.py')
LESSON = '### L{n} Lesson {n}\n- **Trigger:** t\n- **Action:** a\n- **Failure signal:** s\n\n'


def run(*args):
    return subprocess.run([sys.executable, '-I', str(SCRIPT), *map(str, args)], capture_output=True, text=True)


class LessonsLock(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.lessons = self.dir / 'lessons.md'
        self.lessons.write_text('# Lessons\n\n' + LESSON.format(n='01'))

    def proposal(self, name, n):
        path = self.dir / name
        path.write_text(self.lessons.read_text() + LESSON.format(n=n))
        return path

    def base(self):
        out = run('base', '--file', self.lessons)
        self.assertEqual(out.returncode, 0, out.stderr)
        return out.stdout.strip()

    def test_commit_replaces_the_file_and_leaves_it_read_only(self):
        out = run('commit', '--file', self.lessons, '--base', self.base(), '--from', self.proposal('a.md', '02'))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn('### L02', self.lessons.read_text())
        self.assertFalse(self.lessons.stat().st_mode & stat.S_IWUSR, 'lessons.md must stay read-only')

    def test_a_second_writer_from_the_same_read_is_refused(self):
        seen = self.base()
        first = run('commit', '--file', self.lessons, '--base', seen, '--from', self.proposal('a.md', '02'))
        second = run('commit', '--file', self.lessons, '--base', seen, '--from', self.proposal('b.md', '03'))
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(second.returncode, 3, second.stdout + second.stderr)
        self.assertIn('changed since', second.stderr)
        self.assertIn('### L02', self.lessons.read_text())
        self.assertNotIn('### L03', self.lessons.read_text())

    def test_simultaneous_writers_exactly_one_wins(self):
        seen = self.base()
        proposals = [self.proposal(f'p{i}.md', f'{10 + i}') for i in range(6)]
        results = [None] * len(proposals)

        def go(i):
            results[i] = run('commit', '--file', self.lessons, '--base', seen, '--from', proposals[i]).returncode
        threads = [threading.Thread(target=go, args=(i,)) for i in range(len(proposals))]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertEqual(sorted(results), [0] + [3] * (len(proposals) - 1))
        self.assertEqual(self.lessons.read_text().count('### L1'), 1)

    def test_a_stale_lock_from_a_crashed_writer_is_taken_over(self):
        lock = self.dir / '.lessons.lock'
        lock.write_text('crashed')
        old = lock.stat().st_mtime - 3600
        os.utime(lock, (old, old))
        out = run('commit', '--file', self.lessons, '--base', self.base(), '--from', self.proposal('a.md', '02'))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertFalse(lock.exists())

    def test_over_the_lesson_cap_is_refused(self):
        big = self.dir / 'big.md'
        big.write_text('# Lessons\n\n' + ''.join(LESSON.format(n=f'{i:02}') for i in range(1, 32)))
        out = run('commit', '--file', self.lessons, '--base', self.base(), '--from', big)
        self.assertEqual(out.returncode, 2, out.stdout + out.stderr)
        self.assertIn('30', out.stderr)
        self.assertNotIn('### L31', self.lessons.read_text())

    def test_reading_the_base_restores_read_only_after_a_checkout(self):
        self.assertTrue(self.lessons.stat().st_mode & stat.S_IWUSR, 'a fresh copy starts writable')
        self.base()
        self.assertFalse(self.lessons.stat().st_mode & stat.S_IWUSR)

    def test_the_shipped_lessons_file_says_how_to_edit_and_fits_the_cap(self):
        shipped = (SCRIPT.parents[1] / 'references/lessons.md').read_text(encoding='utf-8')
        self.assertIn('scripts/lessons_lock.py', shipped[:1500])
        self.assertLessEqual(shipped.count('\n### L'), 30)


DIGEST = SCRIPT.with_name('session_digest.py')


class SessionDigest(unittest.TestCase):
    def test_outputs_are_owner_only_and_credentials_are_redacted(self):
        tmp = Path(tempfile.mkdtemp()).resolve()
        root, projects = tmp / 'proj', tmp / 'projects'
        root.mkdir()
        encoded = ''.join(c if c.isascii() and c.isalnum() else '-' for c in str(root))
        (projects / encoded).mkdir(parents=True)
        fakes = ['sk-' + 'a1' * 12, 'ghp_' + 'b2' * 15, 'hunter2hunter2', 'AKIA' + 'Z9' * 8]
        said = f'keep this sentence {fakes[0]} and {fakes[1]} password={fakes[2]} {fakes[3]}'
        rows = [{'type': 'user', 'cwd': str(root), 'timestamp': '2026-01-01T00:00:00Z', 'message': {'content': said}},
                {'type': 'assistant', 'timestamp': '2026-01-01T00:01:00Z', 'message': {'content': [
                    {'type': 'tool_use', 'name': 'wrap_up', 'input': {'recap': 'done with ' + fakes[1]}}]}}]
        (projects / encoded / 's.jsonl').write_text('\n'.join(map(json.dumps, rows)))
        out = tmp / 'digest.json'
        out.write_text('x' * 9000)  # an older, longer, world-readable digest
        out.chmod(0o644)
        ran = subprocess.run([sys.executable, '-I', str(DIGEST), str(root), '--out', str(out), '--parts', '2',
                              '--projects', str(projects)], capture_output=True, text=True)
        self.assertEqual(ran.returncode, 0, ran.stderr)
        files = [out, tmp / 'digest.part1.json', tmp / 'digest.part2.json']
        for path in files:
            text = path.read_text()
            json.loads(text)
            if os.name == 'posix':
                self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600, path.name)
            for fake in fakes:
                self.assertNotIn(fake, text)
        self.assertIn('keep this sentence', out.read_text())
        self.assertIn('done with [redacted]', out.read_text())


if __name__ == '__main__':
    unittest.main()
