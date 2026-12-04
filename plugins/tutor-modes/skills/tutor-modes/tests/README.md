# Tutor Modes tests

Repository checks live in `tests/test_tutor_modes.py` at the collection root. They validate
`references/modes.json` (schema v1, nine ids, session kinds) and `SKILL.md` (front matter, link,
body length, no copied shape strings, no host product names).

This folder has no executable fixtures. Hosts that bundle the skill should add their own tests
for parsing, quiz grading and idle resume behavior.