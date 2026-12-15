"""Frontmatter parser, skill validator, and installer for SKILL.md bundles."""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any


def parse_frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        return {}
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}
    meta: dict[str, str] = {}
    cur_key = ""
    for line in lines[1:end_idx]:
        if ":" in line and not line.startswith("  "):
            k, v = line.split(":", 1)
            cur_key = k.strip()
            meta[cur_key] = v.strip().lstrip(">-").strip()
        elif cur_key and line.startswith("  "):
            meta[cur_key] = (meta[cur_key] + " " + line.strip()).strip()
    return meta


def load_skills(skills_root: Path) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    if not skills_root.is_dir():
        return out
    for sub in sorted(skills_root.iterdir()):
        sm = sub / "SKILL.md"
        if not sub.is_dir() or not sm.is_file():
            continue
        txt = sm.read_text(encoding="utf-8")
        meta = parse_frontmatter(txt)
        out.append({"dir_name": sub.name, "path": sm, "meta": meta, "chars": len(txt)})
    return out


def validate_skills_dir(skills_root: Path) -> list[str]:
    errors: list[str] = []
    skills = load_skills(skills_root)
    if not skills:
        return [f"No skills found under {skills_root}"]
    for sk in skills:
        meta = sk["meta"]
        if not meta.get("name"):
            errors.append(f"{sk['dir_name']}: missing frontmatter 'name'")
        elif meta["name"] != sk["dir_name"]:
            errors.append(f"{sk['dir_name']}: frontmatter name '{meta['name']}' mismatches folder name")
        if not meta.get("description"):
            errors.append(f"{sk['dir_name']}: missing frontmatter 'description'")
    return errors


def install_skills(skills_root: Path, target_dir: Path, *, dry_run: bool = False) -> list[str]:
    installed: list[str] = []
    if not dry_run:
        target_dir.mkdir(parents=True, exist_ok=True)
    for sk in load_skills(skills_root):
        dst = target_dir / sk["dir_name"]
        if not dry_run:
            dst.mkdir(parents=True, exist_ok=True)
            shutil.copy2(sk["path"], dst / "SKILL.md")
        installed.append(str(dst / "SKILL.md"))
    return installed
