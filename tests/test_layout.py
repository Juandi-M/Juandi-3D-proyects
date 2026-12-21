"""Check public workshop guides, model names and scratch file exclusions."""

from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "assets/models"


class WorkshopLayout(unittest.TestCase):
    def test_guides(self):
        for guide in [ROOT / "README.md", ROOT / "GETTING_STARTED.md",
                      *MODELS.rglob("README.md")]:
            with self.subTest(guide=guide):
                text = guide.read_text(encoding="utf-8")
                headings = re.findall(r"^#+ .+$", text, re.MULTILINE)
                self.assertEqual(len(headings), len(set(headings)), "Repeated heading")
                for heading in headings:
                    parts = heading.split(" · ")
                    self.assertEqual(len(parts), len(set(parts)), heading)
                lines = [line.strip() for line in text.splitlines() if line.strip()]
                for first, second in zip(lines, lines[1:]):
                    if len(first) > 40:
                        self.assertNotEqual(first, second)
                for link in re.findall(r"\]\(([^)]+)\)", text):
                    path = link.partition("#")[0]
                    if path and "://" not in path and not path.startswith("mailto:"):
                        self.assertTrue((guide.parent / path).exists(), link)

    def test_model_names(self):
        paths = {p.relative_to(MODELS) for p in MODELS.rglob("*") if p.is_file()}
        for path in paths:
            if path.parts[0] == "third-party":
                continue
            with self.subTest(path=path):
                for folder in path.parts[:-1]:
                    self.assertRegex(folder, r"^[a-z0-9]+(-[a-z0-9]+)*$")
                if path.suffix.lower() in {".stl", ".3mf", ".blend", ".png", ".zip"}:
                    self.assertRegex(path.name, r"^(?:[0-9]{2}-)?[A-Z][A-Za-z0-9]*"
                                                r"(?:-[A-Z0-9][A-Za-z0-9]*)*\.[a-z0-9]+$")
                if path.suffix in {".stl", ".3mf"}:
                    partner = ".stl" if path.suffix == ".3mf" else ".3mf"
                    self.assertIn(path.with_suffix(partner), paths)

    @unittest.skipUnless(shutil.which("git"), "Git required for ignore checks")
    def test_ignore_rules(self):
        private = {"local/scene.blend", "run.log", "job.pid", "draft.tmp",
                   "scene.blend1", "scene.blend12", ".cache/data", "blendcache_demo/a"}
        shared = {"assets/models/lamp/Lamp-Body." + ext
                  for ext in ("blend", "png", "3mf", "stl", "zip")}
        with tempfile.TemporaryDirectory() as folder:
            shutil.copy(ROOT / ".gitignore", folder)
            subprocess.run(["git", "init", "-q"], cwd=folder, check=True)
            result = subprocess.run(
                ["git", "-c", "core.excludesFile=.gitignore", "check-ignore", "--stdin", "-z"],
                input=("\0".join(sorted(private | shared)) + "\0").encode(),
                cwd=folder, capture_output=True, check=True)
            self.assertEqual(set(result.stdout.decode().rstrip("\0").split("\0")), private)
