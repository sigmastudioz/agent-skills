# Evidence — Harness Hygiene

Dated **2026-11-21**. Separate Claimed figures from Measured local inventory.

## Claimed

Figures below are **Claimed**: not re-run or independently verified by this skill.

| Claim | Status | Pattern |
| --- | --- | --- |
| Large installed skill/plugin catalogs crowd every-prompt context | Claimed | Clean-room harness: enable only what the job needs |
| Tool/search or code-mode patterns can cut token spend (including ~44% style figures) | Claimed | Code mode / tool search |

Do not promote Claimed percentages as Measured results of this audit script.

## Measured (this machine)

| Fact | Value | How |
| --- | --- | --- |
| Skills under `~/.claude/skills` | about **790** | Local directory walk for `SKILL.md` |
| Description character total | about **132K** | Front-matter `description` lengths summed |
| Token estimate | `ceil(chars / 4)` | Labelled estimate in the audit output |

Re-run `scripts/audit_harness.py` and report the new date and totals; do not copy these
numbers forward as if they were still current.
