#!/usr/bin/env python3
"""Measure installed skill description cost; list MCP names without secrets."""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

WORD_RE = re.compile(r"[a-z0-9]+", re.IGNORECASE)
NEAR_DUP_THRESHOLD = 0.8


def default_roots(home: Optional[Path] = None) -> List[Path]:
    home = Path(home or Path.home()).expanduser()
    candidates = [
        home / ".claude" / "skills",
        home / ".agents" / "skills",
        home / ".claude" / "plugins",
        home / ".codex" / "skills",
    ]
    return [p for p in candidates if p.exists()]


def estimate_tokens(chars: int) -> int:
    """Rough estimate: ceil(chars / 4). Not a model tokenizer."""
    return math.ceil(chars / 4) if chars else 0


def _strip_quotes(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1]
    return value


def parse_front_matter(text: str) -> Dict[str, str]:
    """Parse a YAML-ish SKILL.md front matter block without PyYAML."""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    body = text[3:end].lstrip("\n")
    result: Dict[str, str] = {}
    lines = body.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        if ":" not in line:
            i += 1
            continue
        key, _, rest = line.partition(":")
        key = key.strip()
        rest = rest.strip()
        if rest in (">", "|", ">-", "|-", ">+", "|+"):
            block: List[str] = []
            i += 1
            while i < len(lines):
                nxt = lines[i]
                if nxt and not nxt[0].isspace() and ":" in nxt:
                    break
                block.append(nxt.strip() if rest.startswith(">") else nxt.rstrip("\n"))
                i += 1
            if rest.startswith(">"):
                result[key] = " ".join(p for p in block if p).strip()
            else:
                result[key] = "\n".join(block).strip("\n")
            continue
        if rest == "":
            # possible indented multi-line without indicator; treat as empty until content
            i += 1
            continued: List[str] = []
            while i < len(lines) and lines[i].startswith((" ", "\t")):
                continued.append(lines[i].strip())
                i += 1
            result[key] = " ".join(continued).strip() if continued else ""
            continue
        result[key] = _strip_quotes(rest)
        i += 1
    return result


def iter_skill_md(roots: Sequence[Path]) -> List[Tuple[Path, Path, Path]]:
    """Return (skill_md_path, root, real_path) de-duplicated by resolved path."""
    found: List[Tuple[Path, Path, Path]] = []
    seen_files: Set[Path] = set()
    for root in roots:
        root = Path(root).expanduser()
        if not root.exists():
            continue
        try:
            root_real = root.resolve()
        except OSError:
            continue
        stack = [root]
        visited_dirs: Set[Path] = set()
        while stack:
            current = stack.pop()
            try:
                if current.is_symlink() or current.is_dir():
                    real_dir = current.resolve()
                else:
                    real_dir = None
            except OSError:
                continue
            if current.is_dir() or (current.is_symlink() and current.exists() and current.resolve().is_dir()):
                if real_dir is None or real_dir in visited_dirs:
                    continue
                # stay under intended trees when possible; still allow symlink hops
                visited_dirs.add(real_dir)
                try:
                    children = list(current.iterdir())
                except OSError:
                    continue
                for child in children:
                    stack.append(child)
                continue
            if current.name != "SKILL.md":
                continue
            try:
                if not current.is_file() and not (current.is_symlink() and current.resolve().is_file()):
                    continue
                real = current.resolve()
            except OSError:
                continue
            if real in seen_files:
                continue
            seen_files.add(real)
            found.append((current, root_real, real))
    return found


def word_set(text: str) -> Set[str]:
    return {w.lower() for w in WORD_RE.findall(text or "")}


def jaccard(a: Set[str], b: Set[str]) -> float:
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def find_near_duplicates(skills: Sequence[Dict[str, Any]], threshold: float = NEAR_DUP_THRESHOLD) -> List[Dict[str, Any]]:
    pairs: List[Dict[str, Any]] = []
    prepared = [(s, word_set(s.get("description") or "")) for s in skills]
    for i in range(len(prepared)):
        left, left_words = prepared[i]
        if not (left.get("description") or "").strip():
            continue
        for j in range(i + 1, len(prepared)):
            right, right_words = prepared[j]
            if not (right.get("description") or "").strip():
                continue
            score = jaccard(left_words, right_words)
            if score >= threshold:
                pairs.append({
                    "a": left["name"],
                    "b": right["name"],
                    "score": round(score, 3),
                    "a_path": left["path"],
                    "b_path": right["path"],
                })
    return pairs


def _mcp_names_from_mapping(obj: Any) -> List[str]:
    """Return server names only; never inspect env/command values."""
    if not isinstance(obj, dict):
        return []
    return sorted(str(k) for k in obj.keys())


def collect_mcp_servers(home: Path) -> Dict[str, Any]:
    """Read MCP server *names* from common settings files if present."""
    home = Path(home).expanduser()
    sources: List[Dict[str, Any]] = []
    names: Set[str] = set()

    def absorb(label: str, data: Any) -> None:
        nonlocal names
        if not isinstance(data, dict):
            return
        # Top-level mcpServers
        if "mcpServers" in data:
            found = _mcp_names_from_mapping(data.get("mcpServers"))
            if found:
                sources.append({"file": label, "names": found})
                names.update(found)
        # Project-scoped mcpServers inside ~/.claude.json
        projects = data.get("projects")
        if isinstance(projects, dict):
            for proj_key, proj_val in projects.items():
                if not isinstance(proj_val, dict):
                    continue
                found = _mcp_names_from_mapping(proj_val.get("mcpServers"))
                if found:
                    # Never print full project paths that might include secrets; use a short tag.
                    tag = f"{label}#project"
                    sources.append({"file": tag, "names": found, "project_key_present": True})
                    names.update(found)

    candidates = [
        (home / ".claude.json", "~/.claude.json"),
        (home / ".claude" / "settings.json", "~/.claude/settings.json"),
        (home / ".claude" / "settings.local.json", "~/.claude/settings.local.json"),
        (home / ".cursor" / "mcp.json", "~/.cursor/mcp.json"),
    ]
    for path, label in candidates:
        if not path.is_file():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        absorb(label, data)

    return {
        "count": len(names),
        "names": sorted(names),
        "sources": [{"file": s["file"], "count": len(s["names"]), "names": s["names"]} for s in sources],
    }


def audit(
    roots: Sequence[Path],
    top: int = 30,
    home: Optional[Path] = None,
    measured_on: Optional[str] = None,
) -> Dict[str, Any]:
    home = Path(home or Path.home()).expanduser()
    entries: List[Dict[str, Any]] = []
    for path, root, real in iter_skill_md(roots):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        meta = parse_front_matter(text)
        name = (meta.get("name") or path.parent.name).strip() or path.parent.name
        description = meta.get("description", "")
        # Treat missing key and blank as missing
        has_description = "description" in meta and bool(str(description).strip())
        chars = len(description) if has_description else 0
        entries.append({
            "name": name,
            "description": description if has_description else "",
            "description_chars": chars,
            "est_tokens": estimate_tokens(chars),
            "root": str(root),
            "path": str(path),
            "real_path": str(real),
            "missing_description": not has_description,
        })

    entries.sort(key=lambda e: (-e["description_chars"], e["name"].lower(), e["path"]))
    total_chars = sum(e["description_chars"] for e in entries)
    total_tokens = estimate_tokens(total_chars)

    by_name: Dict[str, List[str]] = defaultdict(list)
    for e in entries:
        by_name[e["name"]].append(e["path"])
    duplicate_names = [
        {"name": name, "count": len(paths), "paths": paths}
        for name, paths in sorted(by_name.items())
        if len(paths) > 1
    ]

    missing = [e["path"] for e in entries if e["missing_description"]]
    near = find_near_duplicates(entries)

    ranked = []
    for i, e in enumerate(entries[: max(0, top)], start=1):
        ranked.append({
            "rank": i,
            "name": e["name"],
            "description_chars": e["description_chars"],
            "est_tokens": e["est_tokens"],
            "root": e["root"],
            "path": e["path"],
        })

    return {
        "measured_on": measured_on or date.today().isoformat(),
        "token_estimate_note": "est. tokens = ceil(description_chars / 4); not a model tokenizer",
        "roots": [str(Path(r).expanduser()) for r in roots],
        "totals": {
            "skills": len(entries),
            "description_chars": total_chars,
            "est_tokens": total_tokens,
        },
        "top": ranked,
        "skills": entries,
        "duplicate_names": duplicate_names,
        "near_duplicate_descriptions": near,
        "missing_descriptions": missing,
        "mcp": collect_mcp_servers(home),
    }


def format_table(report: Dict[str, Any]) -> str:
    lines: List[str] = []
    lines.append(f"Harness hygiene audit — measured_on={report['measured_on']}")
    lines.append(report["token_estimate_note"])
    lines.append("roots: " + ", ".join(report["roots"]) if report["roots"] else "roots: (none)")
    lines.append("")
    header = f"{'rank':>4}  {'name':<36}  {'chars':>7}  {'est_tok':>7}  root  path"
    lines.append(header)
    lines.append("-" * len(header))
    for row in report["top"]:
        lines.append(
            f"{row['rank']:>4}  {row['name'][:36]:<36}  {row['description_chars']:>7}  "
            f"{row['est_tokens']:>7}  {row['root']}  {row['path']}"
        )
    t = report["totals"]
    lines.append("")
    lines.append(
        f"TOTALS  skills={t['skills']}  description_chars={t['description_chars']}  "
        f"est_tokens={t['est_tokens']}"
    )
    dups = report["duplicate_names"]
    lines.append("")
    lines.append(f"Duplicate names: {len(dups)}")
    for d in dups:
        lines.append(f"  - {d['name']} ({d['count']}): " + "; ".join(d["paths"]))
    near = report["near_duplicate_descriptions"]
    lines.append("")
    lines.append(f"Near-duplicate descriptions (Jaccard>={NEAR_DUP_THRESHOLD}): {len(near)}")
    for n in near:
        lines.append(f"  - {n['a']} ~ {n['b']} ({n['score']})")
    missing = report["missing_descriptions"]
    lines.append("")
    lines.append(f"Missing descriptions: {len(missing)}")
    for path in missing:
        lines.append(f"  - {path}")
    mcp = report["mcp"]
    lines.append("")
    lines.append(f"MCP servers: count={mcp['count']}")
    if mcp["names"]:
        lines.append("  names: " + ", ".join(mcp["names"]))
    for src in mcp.get("sources", []):
        lines.append(f"  source {src['file']}: {src['count']} — " + ", ".join(src["names"]))
    return "\n".join(lines) + "\n"


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--roots",
        nargs="*",
        default=None,
        help="Skill roots to walk (default: ~/.claude/skills, ~/.agents/skills, ~/.claude/plugins, ~/.codex/skills if present)",
    )
    parser.add_argument("--json", dest="json_out", default=None, help="Write full report JSON to this path")
    parser.add_argument("--top", type=int, default=30, help="Rows in the text table (default 30)")
    parser.add_argument(
        "--home",
        default=None,
        help="Home directory for MCP settings discovery (default: user home; for tests)",
    )
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)
    home = Path(args.home).expanduser() if args.home else Path.home()
    if args.roots is None:
        roots = default_roots(home)
    else:
        roots = [Path(r).expanduser() for r in args.roots]
    report = audit(roots, top=args.top, home=home)
    text = format_table(report)
    sys.stdout.write(text)
    if args.json_out:
        out = Path(args.json_out).expanduser()
        out.parent.mkdir(parents=True, exist_ok=True)
        # JSON omits nothing sensitive: MCP section already names-only
        out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
