"""Runtime checks for harness-hygiene audit: de-dupe, near-dups, no secret leakage."""
import importlib.util
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "plugins/harness-hygiene/skills/harness-hygiene/scripts/audit_harness.py"

spec = importlib.util.spec_from_file_location("audit_harness", SCRIPT)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


def write_skill(folder: Path, name: str, description=None, body="# Skill\n"):
    folder.mkdir(parents=True, exist_ok=True)
    lines = ["---", f"name: {name}"]
    if description is None:
        pass
    elif description == "":
        lines.append("description: \"\"")
    else:
        lines.append(f"description: {description}")
    lines.append("---")
    lines.append(body)
    (folder / "SKILL.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return folder / "SKILL.md"


class HarnessHygieneAudit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name).resolve()
        self.skills_a = self.home / "skills_a"
        self.skills_b = self.home / "skills_b"
        self.skills_a.mkdir()
        self.skills_b.mkdir()

        # Shared wording so Jaccard stays >= 0.8
        desc_a = (
            "Audit installed skills plugins and MCP servers for context cost "
            "on every prompt across long agent runs"
        )
        desc_near = (
            "Audit installed skills plugins and MCP servers for context cost "
            "on every prompt across long agent sessions"
        )

        self.path_alpha = write_skill(self.skills_a / "alpha", "twin", desc_a)
        self.path_beta = write_skill(
            self.skills_a / "beta",
            "twin",
            "Completely unrelated helper for drawing vector icons only",
        )
        self.path_gamma = write_skill(self.skills_a / "gamma", "gamma", desc_near)
        self.path_delta = write_skill(self.skills_a / "delta", "delta")  # missing description

        # Same real skill via a second root symlink (must de-dupe)
        os.symlink(self.skills_a / "alpha", self.skills_b / "alpha-link", target_is_directory=True)

        # Fake settings with secrets that must never appear in output
        claude_json = {
            "mcpServers": {
                "fake-mcp": {
                    "command": "npx",
                    "args": ["-y", "fake-mcp"],
                    "env": {
                        "API_KEY": "super-secret-key-do-not-leak",
                        "TOKEN": "another-secret-value-xyz",
                    },
                }
            }
        }
        (self.home / ".claude.json").write_text(json.dumps(claude_json), encoding="utf-8")

    def test_audit_totals_duplicates_near_dups_missing_and_symlink_dedupe(self):
        report = audit.audit(
            [self.skills_a, self.skills_b],
            top=10,
            home=self.home,
            measured_on="2026-11-21",
        )
        self.assertEqual(report["totals"]["skills"], 4)
        self.assertEqual(len(report["skills"]), 4)

        names = sorted(s["name"] for s in report["skills"])
        self.assertEqual(names, ["delta", "gamma", "twin", "twin"])

        dup_names = {d["name"]: d for d in report["duplicate_names"]}
        self.assertIn("twin", dup_names)
        self.assertEqual(dup_names["twin"]["count"], 2)

        self.assertTrue(report["near_duplicate_descriptions"])
        pair_names = {
            frozenset((n["a"], n["b"])) for n in report["near_duplicate_descriptions"]
        }
        self.assertIn(frozenset(("twin", "gamma")), pair_names)
        for n in report["near_duplicate_descriptions"]:
            if frozenset((n["a"], n["b"])) == frozenset(("twin", "gamma")):
                self.assertGreaterEqual(n["score"], 0.8)

        missing = report["missing_descriptions"]
        self.assertEqual(len(missing), 1)
        self.assertTrue(any(Path(p).name == "SKILL.md" and "delta" in p for p in missing))

        real_paths = [s["real_path"] for s in report["skills"]]
        self.assertEqual(len(real_paths), len(set(real_paths)))
        alpha_real = str(self.path_alpha.resolve())
        self.assertEqual(sum(1 for p in real_paths if p == alpha_real), 1)

        self.assertEqual(report["mcp"]["count"], 1)
        self.assertEqual(report["mcp"]["names"], ["fake-mcp"])

    def test_default_roots_include_codex_and_count_shared_skill_once(self):
        shared = write_skill(self.home / ".claude/skills/shared", "shared", "Shared instructions")
        codex = self.home / ".codex/skills"
        write_skill(codex / "codex-only", "codex-only", "Codex instructions")
        (codex / "shared").symlink_to(shared.parent, target_is_directory=True)
        out = self.home / "audit.json"
        with patch.object(sys, "stdout", io.StringIO()):
            self.assertEqual(audit.main(["--home", str(self.home), "--json", str(out)]), 0)
        report = json.loads(out.read_text())
        self.assertCountEqual([s["name"] for s in report["skills"]], ["shared", "codex-only"])
        self.assertEqual(report["totals"]["skills"], 2)

    def test_no_secrets_printed_from_claude_json(self):
        buf = io.StringIO()
        with patch.object(sys, "stdout", buf):
            code = audit.main([
                "--roots", str(self.skills_a), str(self.skills_b),
                "--home", str(self.home),
                "--top", "5",
            ])
        self.assertEqual(code, 0)
        out = buf.getvalue()
        self.assertIn("fake-mcp", out)
        self.assertNotIn("super-secret-key-do-not-leak", out)
        self.assertNotIn("another-secret-value-xyz", out)
        self.assertNotIn("API_KEY", out)
        dumped = json.dumps(audit.audit([self.skills_a], home=self.home))
        self.assertNotIn("super-secret-key-do-not-leak", dumped)
        self.assertNotIn("another-secret-value-xyz", dumped)

    def test_front_matter_multiline_and_quotes(self):
        folder = self.home / "fm"
        folder.mkdir()
        (folder / "SKILL.md").write_text(
            "---\n"
            "name: \"quoted-name\"\n"
            "description: >\n"
            "  First line of description\n"
            "  Second line continues\n"
            "---\n"
            "# Body\n",
            encoding="utf-8",
        )
        meta = audit.parse_front_matter((folder / "SKILL.md").read_text(encoding="utf-8"))
        self.assertEqual(meta["name"], "quoted-name")
        self.assertIn("First line", meta["description"])
        self.assertIn("Second line", meta["description"])


if __name__ == "__main__":
    unittest.main()
