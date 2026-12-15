import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

from skill_pack import install_skills, load_skills, validate_skills_dir


class SoloFounderSkillsTests(unittest.TestCase):
    def test_all_seven_skills_valid_and_installable(self) -> None:
        skills_dir = ROOT / "skills"
        self.assertEqual(validate_skills_dir(skills_dir), [])
        loaded = load_skills(skills_dir)
        self.assertEqual(len(loaded), 7)

        with tempfile.TemporaryDirectory() as td:
            target = Path(td) / "installed"
            dry = install_skills(skills_dir, target, dry_run=True)
            self.assertEqual(len(dry), 7)
            self.assertFalse(target.exists())

            real = install_skills(skills_dir, target, dry_run=False)
            self.assertEqual(len(real), 7)
            for p in real:
                self.assertTrue(Path(p).is_file())

        cli = subprocess.run(
            [sys.executable, "-m", "skill_pack.cli", "validate"],
            check=False,
            cwd=ROOT,
            env=dict(os.environ, PYTHONPATH=str(ROOT / "src")),
            capture_output=True,
            text=True,
        )
        self.assertEqual(cli.returncode, 0, cli.stderr)
        self.assertTrue(json.loads(cli.stdout)["ok"])

    def test_hygiene_no_secrets_private_domains_or_dashes(self) -> None:
        banned = [
            "kopek" + "tides",
            "altdata" + "feeds",
            "shinns" + "list",
            "shinn" + "gov",
            "livepolitical" + "data",
            "shinn" + "company",
            "l5o." + "io",
            "rentcap" + "atlas",
            "muse-" + "desktop",
        ]
        home_pat = re.compile(r"\x2fUsers\x2f")
        ts_pat = re.compile(r"\b100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d+\.\d+\b")
        mit_pat = re.compile(r"\b" + "MI" + r"T\b")
        for p in ROOT.rglob("*"):
            if not p.is_file() or any(part in {".git", "__pycache__", ".venv", "venv", ".pytest_cache"} or part.endswith(".egg-info") for part in p.parts):
                continue
            txt = p.read_text(encoding="utf-8", errors="replace")
            self.assertNotIn("\u2014", txt, f"em-dash in {p}")
            self.assertNotIn("\u2013", txt, f"en-dash in {p}")
            self.assertIsNone(home_pat.search(txt), f"home path in {p}")
            self.assertIsNone(ts_pat.search(txt), f"tailscale IP in {p}")
            self.assertIsNone(mit_pat.search(txt), f"unexpected license term in {p}")
            low = txt.lower()
            for dom in banned:
                self.assertNotIn(dom, low, f"private domain in {p}")


if __name__ == "__main__":
    unittest.main()
