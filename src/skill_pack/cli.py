"""CLI entrypoint for solo-founder-skills."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .validator import install_skills, load_skills, validate_skills_dir


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate and install SKILL.md agent playbooks")
    parser.add_argument("--skills-dir", default=str(Path(__file__).resolve().parents[2] / "skills"))
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate", help="Validate all skill folders and frontmatter")
    p_inst = sub.add_parser("install", help="Install skills to a target directory")
    p_inst.add_argument("--target", required=True)
    p_inst.add_argument("--dry-run", action="store_true")

    args = parser.parse_args(argv)
    sdir = Path(args.skills_dir)
    if args.cmd == "validate":
        errs = validate_skills_dir(sdir)
        skills = [s["dir_name"] for s in load_skills(sdir)]
        print(json.dumps({"ok": not errs, "skills": skills, "errors": errs}, indent=2))
        return 0 if not errs else 1
    if args.cmd == "install":
        errs = validate_skills_dir(sdir)
        if errs:
            print(json.dumps({"ok": False, "errors": errs}, indent=2))
            return 1
        paths = install_skills(sdir, Path(args.target), dry_run=args.dry_run)
        print(json.dumps({"ok": True, "dry_run": args.dry_run, "installed": paths}, indent=2))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
