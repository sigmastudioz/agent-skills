"""Checks for the tutor-modes skill table and SKILL.md (no network)."""
import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/tutor-modes"
SKILL = PLUGIN / "skills/tutor-modes"
MODES = SKILL / "references/modes.json"
SKILL_MD = SKILL / "SKILL.md"
REFERENCE_SHA256 = (
    "1116f1b7b1e960208758ed1feead93884bca3a528ce6910aade7299e0e045e7c"
)
EXPECTED_IDS = {
    "simplify",
    "eighty_twenty",
    "sticky_notes",
    "feynman",
    "mind_map",
    "quiz",
    "study_sheet",
    "first_principles",
    "socratic",
}
SESSION_IDS = {"quiz", "feynman", "socratic"}
BANNED_PRODUCTS = ("Riley", "Claude", "Cursor", "Codex")


def load_modes():
    return json.loads(MODES.read_text(encoding="utf-8"))


def skill_parts():
    text = SKILL_MD.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    return parts[1], parts[2]


class ModesTable(unittest.TestCase):
    def test_modes_json_utf8_and_version_one(self):
        data = load_modes()
        self.assertEqual(data["version"], 1)
        self.assertIsInstance(data["modes"], list)

    def test_nine_expected_ids(self):
        ids = {m["id"] for m in load_modes()["modes"]}
        self.assertEqual(ids, EXPECTED_IDS)

    def test_unique_ids(self):
        ids = [m["id"] for m in load_modes()["modes"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_required_fields_nonempty(self):
        for mode in load_modes()["modes"]:
            for key in ("id", "title", "kind", "shape", "voice"):
                self.assertTrue(str(mode.get(key, "")).strip(), f"{mode.get('id')}: {key}")
            names = mode.get("names")
            self.assertIsInstance(names, list)
            self.assertTrue(names)
            self.assertTrue(all(isinstance(n, str) and n.strip() for n in names))

    def test_session_kind_only_for_quiz_feynman_socratic(self):
        for mode in load_modes()["modes"]:
            if mode["id"] in SESSION_IDS:
                self.assertEqual(mode["kind"], "session", mode["id"])
            else:
                self.assertEqual(mode["kind"], "one_shot", mode["id"])

    def test_no_bare_map_in_names(self):
        for mode in load_modes()["modes"]:
            for name in mode["names"]:
                self.assertNotEqual(name.strip().lower(), "map", mode["id"])

    def test_modes_json_matches_reference_sha256(self):
        digest = hashlib.sha256(MODES.read_bytes()).hexdigest()
        self.assertEqual(digest, REFERENCE_SHA256)


class SkillDocument(unittest.TestCase):
    def test_frontmatter_name_and_no_triggers(self):
        front, _ = skill_parts()
        self.assertRegex(front, r"(?m)^name:\s+tutor-modes\s*$")
        self.assertNotRegex(front, r"(?m)^triggers\s*:")

    def test_links_references_modes_json(self):
        _, body = skill_parts()
        self.assertIn("references/modes.json", body)

    def test_body_longer_than_1500_characters(self):
        _, body = skill_parts()
        self.assertGreater(len(body), 1500)

    def test_body_copies_no_shape_strings_from_table(self):
        _, body = skill_parts()
        for mode in load_modes()["modes"]:
            self.assertNotIn(mode["shape"], body, mode["id"])

    def test_body_names_no_host_products(self):
        _, body = skill_parts()
        for product in BANNED_PRODUCTS:
            self.assertNotIn(product, body)


if __name__ == "__main__":
    unittest.main()