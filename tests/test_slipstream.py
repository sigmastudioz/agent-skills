"""Slipstream: behaviour checks on synthetic data only (no real logs, homes or network)."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugins/slipstream/skills/slipstream"
PY = sys.executable


def run(args, stdin="", env=None, timeout=120):
    e = dict(os.environ, **(env or {}))
    return subprocess.run(args, input=stdin, capture_output=True, text=True, env=e, timeout=timeout)


def skill_md(root, name, body="body"):
    d = Path(root) / name
    d.mkdir(parents=True)
    (d / "SKILL.md").write_text(f"---\nname: {name}\ndescription: test {name} skill\n---\n{body}\n")


class GuardTests(unittest.TestCase):
    def decide(self, cmd):
        out = run([PY, SKILL / "hooks/slip_guard.py"], json.dumps({"tool_input": {"command": cmd}})).stdout
        return "deny" if '"deny"' in out else "allow"

    def test_bare_sleep_denied_shell_wait_allowed(self):
        self.assertEqual(self.decide("sleep 30"), "deny")
        self.assertEqual(self.decide("sleep 30 && gh run view 1"), "deny")
        self.assertEqual(self.decide("sleep 2"), "allow")
        self.assertEqual(self.decide("until curl -s localhost; do sleep 5; done"), "allow")
        self.assertEqual(self.decide("npm test"), "allow")

    def test_wait_for_ready_and_timeout(self):
        with tempfile.TemporaryDirectory() as d:
            flag = Path(d) / "ready"
            flag.touch()
            ok = run(["bash", SKILL / "scripts/wait_for.sh", "--timeout", "5", "--every", "1", "--", "test", "-f", str(flag)])
            self.assertEqual(ok.returncode, 0)
            late = run(["bash", SKILL / "scripts/wait_for.sh", "--timeout", "2", "--every", "1", "--", "test", "-f", str(Path(d) / "never")])
            self.assertEqual(late.returncode, 124)


class HintTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        cat = Path(self.tmp.name) / "catalog.tsv"
        rows = [("detecting-kerberoasting-attacks", "Detect Kerberoasting in Kerberos TGS logs"),
                ("localization", "Localize game UI text"), ("airflow-dag-patterns", "Airflow DAG patterns"),
                ("evaluation", "Evaluate models"), ("dark-mode", "Dark mode toggles")]
        cat.write_text("".join(f"{n}\tskills\t{d}\t/x/{n}/SKILL.md\n" for n, d in rows))
        self.env = {"SKILL_CATALOG": str(cat), "SKILL_ALIASES": str(Path(self.tmp.name) / "none.json"),
                    "SKILL_LISTED_DIRS": str(Path(self.tmp.name) / "listed")}

    def tearDown(self):
        self.tmp.cleanup()

    def hint(self, prompt):
        out = run([PY, SKILL / "hooks/slip_hint.py"], json.dumps({"prompt": prompt, "cwd": "."}), self.env).stdout
        return json.loads(out)["hookSpecificOutput"]["additionalContext"] if out.strip() else ""

    def test_specialist_requests_get_the_right_skill(self):
        self.assertIn("detecting-kerberoasting-attacks", self.hint("Help me detect Kerberoasting attacks in our logs"))
        self.assertIn("localization", self.hint("Set up localization for my game"))
        self.assertIn("airflow-dag-patterns", self.hint("Which Airflow DAG patterns fit the daily job?"))
        # 2 of 3 name words is deliberately not enough: it raised noise on a real catalog with no recall gain
        self.assertEqual(self.hint("Write an Airflow DAG for the daily job"), "")

    def test_app_notices_never_trigger_hints(self):
        notice = ("<system-reminder>The session \"Continue Slipstream rollout\" finished a turn. Kerberoasting "
                  "attacks detection and localization notes.</system-reminder>\n"
                  "<side-sessions-event>None of the sessions you started is working now.</side-sessions-event>")
        self.assertEqual(self.hint(notice), "")
        self.assertEqual(self.hint(notice + "\nAll right, where are we with this?"), "")
        self.assertIn("detecting-kerberoasting-attacks", self.hint(notice + "\nHelp me detect Kerberoasting attacks"))

    def test_handbacks_and_carried_summaries_never_trigger_hints(self):
        report = "Detecting Kerberoasting attacks: rule written and localization checked."
        handback = (f"Another Claude session sent a message: <agent-message from=\"a9d9\"> [Subagent hand-back] "
                    f"The text below is the final report. {report}</agent-message>")
        carried = f"This session is being continued from a previous conversation. Summary: {report}"
        for p in (handback, carried, f"<agent-message from=\"x\">{report}</agent-message>"):
            self.assertEqual(self.hint(p), "", p[:40])
        self.assertIn("detecting-kerberoasting-attacks", self.hint("Help me detect Kerberoasting attacks"))

    def test_everyday_and_machine_messages_stay_silent(self):
        for p in ("fix the typo in the README", "ok do it", "rename this variable everywhere",
                  "bxyz toolu_01abc /private/tmp/task.output completed"):
            self.assertEqual(self.hint(p), "", p)


class MeterTests(unittest.TestCase):
    def test_silent_small_then_one_nudge(self):
        with tempfile.TemporaryDirectory() as d:
            t = Path(d) / "s.jsonl"

            def write(ctxs):
                t.write_text("".join(json.dumps({"type": "assistant", "message": {"usage": {
                    "input_tokens": 0, "cache_read_input_tokens": c, "cache_creation_input_tokens": 0}}}) + "\n" for c in ctxs))
            ev = json.dumps({"transcript_path": str(t), "session_id": f"test-{os.getpid()}"})
            env = {"TMPDIR": d}
            write([40000, 60000])
            self.assertEqual(run([PY, SKILL / "hooks/slip_meter.py"], ev, env).stdout.strip(), "")
            write([40000, 200000])
            self.assertIn("handoff", run([PY, SKILL / "hooks/slip_meter.py"], ev, env).stdout)
            self.assertEqual(run([PY, SKILL / "hooks/slip_meter.py"], ev, env).stdout.strip(), "")

    def test_handoff_route_follows_the_app(self):
        cases = {"claude-desktop": ("start_session", '\\"fresh\\"', "Do not start it yourself"),
                 "cli": ("/clear", "continue from"), None: ("fresh session that starts from the handoff file",)}
        for app, wanted in cases.items():
            with tempfile.TemporaryDirectory() as d, self.subTest(app=app):
                t = Path(d) / "s.jsonl"
                rows = [{"type": "user", "entrypoint": app, "message": {"content": "hi"}}] if app else []
                rows += [{"type": "assistant", "message": {"usage": {"cache_read_input_tokens": c}}} for c in (90000, 250000)]
                t.write_text("".join(json.dumps(r) + "\n" for r in rows))
                ev = json.dumps({"transcript_path": str(t), "session_id": f"route-{app}-{os.getpid()}"})
                out = run([PY, SKILL / "hooks/slip_meter.py"], ev, {"TMPDIR": d}).stdout
                for w in wanted:
                    self.assertIn(w, out)
                self.assertIn("never mid-step", out)
                if app != "claude-desktop":
                    self.assertNotIn("start_session", out)

    def test_nudges_again_after_compaction(self):
        with tempfile.TemporaryDirectory() as d:
            t = Path(d) / "s.jsonl"
            ev = json.dumps({"transcript_path": str(t), "session_id": f"compact-{os.getpid()}"})

            def nudged(ctxs):
                t.write_text("".join(json.dumps({"type": "assistant", "message": {"usage": {
                    "cache_read_input_tokens": c}}}) + "\n" for c in ctxs))
                return bool(run([PY, SKILL / "hooks/slip_meter.py"], ev, {"TMPDIR": d}).stdout.strip())
            self.assertTrue(nudged([100000, 600000]))
            self.assertFalse(nudged([100000, 600000, 150000]))           # compacted: back under the line
            self.assertTrue(nudged([100000, 600000, 150000, 350000]))    # regrew: nudge again
            self.assertFalse(nudged([100000, 600000, 150000, 360000]))   # once per band

    def test_handoff_report_counts_follow_through(self):
        with tempfile.TemporaryDirectory() as d:
            proj = Path(d) / "proj"
            proj.mkdir()
            nudge = {"type": "attachment", "attachment": {"content": "slipstream: this session now re-sends ~250K"}}
            call = {"type": "assistant", "message": {"usage": {"cache_read_input_tokens": 250000}, "content": []}}
            write = {"type": "assistant", "message": {"usage": {"cache_read_input_tokens": 260000}, "content": [
                {"type": "tool_use", "name": "Write", "input": {"file_path": "/p/HANDOFF.md"}},
                {"type": "tool_use", "name": "mcp__ccd_session__start_session", "input": {}}]}}
            (proj / "a.jsonl").write_text("".join(json.dumps(r) + "\n" for r in (call, nudge, write, call)))
            (proj / "b.jsonl").write_text(json.dumps({"type": "user", "message": {"content": "continue from HANDOFF.md"}}) + "\n")
            out = run([PY, SKILL / "scripts/handoff_report.py", "--root", d], "", {}).stdout
            self.assertIn("1 reached the handoff threshold", out)
            self.assertIn("handoff file written:      1/1", out)
            self.assertIn("fresh-session card shown:  1/1", out)
            self.assertIn("started from a card or handoff: 1", out)
            self.assertIn("2 calls", out)


class MeterBoardTests(unittest.TestCase):
    """`slip_meter.py --board TRANSCRIPT`: the meter's own figure as markdown for a pane beside the chat."""

    def board(self, ctxs, env=None, extra=()):
        with tempfile.TemporaryDirectory() as d:
            t = Path(d) / "s.jsonl"
            rows = [{"type": "assistant", "message": {"usage": {"cache_read_input_tokens": c}}} for c in ctxs]
            t.write_text("".join(json.dumps(r) + "\n" for r in rows)
                         + "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in extra))
            r = run([PY, SKILL / "hooks/slip_meter.py", "--board", str(t)], "", dict(env or {}, TMPDIR=d))
            self.assertEqual(sorted(p.name for p in Path(d).iterdir()), ["s.jsonl"])  # reads only: no nudge state
            return r

    def test_board_shows_resend_trend_and_when_the_handoff_comes(self):
        r = self.board([40000, 60000, 80000])
        self.assertEqual(r.returncode, 0, r.stderr)
        out = r.stdout
        self.assertTrue(out.startswith("## Context\n"), out)
        self.assertRegex(out, r"Drawn \d{4}-\d{2}-\d{2} \d{2}:\d{2} UTC from this session's transcript, 3 calls\.")
        self.assertIn("This session re-sends about **80K tokens** on every call: 40K of conversation on top of a "
                      "40K start.", out)
        self.assertIn("**Trend:** +20.0K per call over the last 2 calls (40K to 80K).", out)
        self.assertIn("**Hand-off:** not yet. The meter asks for one at about 140K per call, 60K from now "
                      "(about 3 calls at this pace).", out)

    def test_board_says_the_handoff_is_due_past_the_meter_line(self):
        out = self.board([40000, 200000]).stdout
        self.assertIn("**Hand-off:** due. At the next task boundary, never mid-step, write a handoff and continue in "
                      "a fresh session from about 40K per call instead of 200K. The meter asks again at about 240K.",
                      out)

    def test_board_follows_the_meter_settings(self):
        out = self.board([40000, 60000, 80000], {"SLIPSTREAM_GROWTH": "30000", "SLIPSTREAM_STEP": "10000"}).stdout
        self.assertIn("**Hand-off:** due.", out)
        self.assertIn("The meter asks again at about 90K.", out)

    def test_board_trend_counts_calls_since_the_last_compaction(self):
        out = self.board([100000, 600000, 150000, 160000]).stdout
        self.assertIn("**Trend:** +10.0K per call over the last 1 call (150K to 160K). 1 compaction so far; the "
                      "trend counts calls since it.", out)

    def test_board_uses_the_hooks_figure_and_skips_subagent_calls(self):
        # written compactly, as Claude Code writes its transcripts
        side = json.loads(json.dumps({"type": "assistant", "isSidechain": True, "message": {"usage": {
            "cache_read_input_tokens": 900000}}}, separators=(",", ":")))
        out = self.board([90000, 250000], extra=[side]).stdout
        self.assertIn("about **250K tokens** on every call: 160K of conversation on top of a 90K start.", out)
        with tempfile.TemporaryDirectory() as d:  # the hook, on the same calls, names the same figure
            t = Path(d) / "s.jsonl"
            t.write_text("".join(json.dumps({"type": "assistant", "message": {"usage": {
                "cache_read_input_tokens": c}}}) + "\n" for c in (90000, 250000)) + json.dumps(side, separators=(",", ":"))
                + "\n")
            ev = json.dumps({"transcript_path": str(t), "session_id": f"same-{os.getpid()}"})
            self.assertIn("re-sends ~250K tokens", run([PY, SKILL / "hooks/slip_meter.py"], ev, {"TMPDIR": d}).stdout)

    def test_board_with_no_calls_yet(self):
        r = self.board([])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("No calls measured yet.", r.stdout)

    def test_board_on_a_missing_transcript_says_it_cannot_read(self):
        with tempfile.TemporaryDirectory() as d:
            gone = Path(d) / "gone.jsonl"
            r = run([PY, SKILL / "hooks/slip_meter.py", "--board", str(gone)], "", {"TMPDIR": d})
            self.assertEqual((r.returncode, r.stdout), (2, ""))
            self.assertIn(f"slipstream: cannot read {gone}: No such file or directory", r.stderr)


class LifecycleTests(unittest.TestCase):
    def test_apply_promote_undo_restores_exactly(self):
        with tempfile.TemporaryDirectory() as home:
            h = Path(home)
            for n in ("alpha", "beta", "graphify", "gamma-helper"):
                skill_md(h / ".claude/skills", n)
            with open(h / ".claude/skills/graphify/SKILL.md", "a") as f:
                f.write("Then use gamma-helper.\n")
            old = __import__("time").time() - 90 * 86400  # installed long ago
            for n in ("alpha", "beta", "graphify", "gamma-helper"):
                os.utime(h / ".claude/skills" / n, (old, old))
            skill_md(h / ".claude/skills", "fresh-skill")  # installed today, never used yet
            (h / ".claude/CLAUDE.md").write_text("Use graphify.\n")
            (h / ".codex/skills").mkdir(parents=True)
            (h / ".codex/AGENTS.md").write_text("# agents\n")
            (h / ".claude/projects/p").mkdir(parents=True)
            (h / ".codex/sessions").mkdir(parents=True)
            settings = {"enabledPlugins": {}, "hooks": {"PreToolUse": [{"matcher": "Edit", "hooks": [{"type": "command", "command": "echo keep"}]}]}}
            (h / ".claude/settings.json").write_text(json.dumps(settings))
            env = {"HOME": home}
            r = run([PY, SKILL / "scripts/lean_setup.py", "--apply"], env=env, timeout=300)
            self.assertEqual(r.returncode, 0, r.stderr)
            listed = set(os.listdir(h / ".claude/skills"))
            self.assertEqual(listed, {"graphify", "gamma-helper", "fresh-skill", "skill-library", "slipstream"})
            (h / ".claude/projects/p/s.jsonl").write_text(json.dumps({"type": "assistant", "timestamp": "2099-01-01T00:00:00Z",
                "message": {"content": [{"type": "tool_use", "name": "Skill", "input": {"skill": "beta"}}], "usage": {"input_tokens": 1}}}, separators=(",", ":")) + "\n")
            os.utime(h / ".claude/projects/p/s.jsonl")
            r = run([PY, h / ".claude/skill-library/slipstream/scripts/lean_setup.py", "--refresh"], env=env, timeout=300)
            self.assertIn("beta", os.listdir(h / ".claude/skills"), r.stdout + r.stderr)
            self.assertIn("fresh-skill", os.listdir(h / ".claude/skills"), "new skill archived during grace")
            r = run([PY, SKILL / "scripts/lean_setup.py", "--undo"], env=env, timeout=300)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(set(os.listdir(h / ".claude/skills")), {"alpha", "beta", "graphify", "gamma-helper", "fresh-skill"})
            self.assertEqual(json.loads((h / ".claude/settings.json").read_text()), settings)
            self.assertEqual((h / ".codex/AGENTS.md").read_text(), "# agents\n")


class CatalogTrustTests(unittest.TestCase):
    def test_only_installed_skills_are_indexed(self):
        with tempfile.TemporaryDirectory() as home:
            h = Path(home)
            skill_md(h / ".claude/skills", "mine")
            skill_md(h / ".claude/plugins/marketplaces/m/plugins/x/skills", "uninstalled-third-party")
            skill_md(h / ".claude/plugins/cache/m/enabled-plugin/1.0.0/skills", "from-enabled")
            skill_md(h / ".claude/plugins/cache/m/disabled-plugin/1.0.0/skills", "from-disabled")
            (h / ".claude/settings.json").write_text(json.dumps({"enabledPlugins": {
                "enabled-plugin@m": True, "disabled-plugin@m": False}}))
            out = h / "catalog.tsv"
            r = run([PY, SKILL / "scripts/build_catalog.py", "--out", str(out)], env={"HOME": home})
            self.assertEqual(r.returncode, 0, r.stderr)
            names = {l.split("\t")[0] for l in out.read_text().splitlines()}
            self.assertIn("mine", names)
            self.assertIn("from-enabled", names)
            self.assertNotIn("uninstalled-third-party", names)
            self.assertNotIn("from-disabled", names)


class PackageTests(unittest.TestCase):
    def test_no_publisher_machine_paths_or_personal_data(self):
        for p in (ROOT / "plugins/slipstream").rglob("*"):
            if p.is_file() and p.suffix in {".py", ".md", ".sh", ".json", ".svg", ".mdc"}:
                t = p.read_text(errors="ignore")
                for bad in ("/Users/", "/private/tmp", "@gmail"):
                    self.assertNotIn(bad, t, f"{p}: {bad}")

    def test_prerequisites_declared_and_consent_required(self):
        skill = (SKILL / "SKILL.md").read_text()
        self.assertIn("Before first use", skill)
        self.assertIn("python3 --version", skill)
        self.assertIn("never install silently", skill)
        self.assertIn("guidance-only mode", skill)

    def test_standard_library_only(self):
        import ast
        allowed = set(sys.stdlib_module_names) | {"analyze", "closure", "slip_hint"}
        for p in SKILL.rglob("*.py"):
            for node in ast.walk(ast.parse(p.read_text())):
                names = [a.name for a in node.names] if isinstance(node, ast.Import) else \
                    [node.module] if isinstance(node, ast.ImportFrom) and node.module and not node.level else []
                for n in names:
                    self.assertIn(n.split(".")[0], allowed, f"{p.name} imports non-stdlib {n}")

    def test_production_modules_under_600_lines(self):
        for p in (SKILL).rglob("*.py"):
            self.assertLessEqual(len(p.read_text().splitlines()), 600, p)


if __name__ == "__main__":
    unittest.main()
