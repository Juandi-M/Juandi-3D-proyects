"""Run the documented entry point in a fresh copy, including paths with spaces."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class StartupTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "3D Workshop"
        self.script = self.root / "cli/start.py"
        self.source = self.root / "assets/models/third-party/jetpack/Jetpack.STL"
        self.copy = self.root / "local/experiments/Jetpack.STL"
        for path in (self.script, self.source):
            path.parent.mkdir(parents=True)
            shutil.copyfile(ROOT / path.relative_to(self.root), path)

    def start(self, check=True):
        return subprocess.run(
            [sys.executable, str(self.script)], cwd=self.root.parent, check=check
        )

    def test_first_run_and_local_edits(self):
        original = self.source.read_bytes()
        self.start()
        self.assertEqual(self.copy.read_bytes(), original)
        for name in ("private-models", "renders", "cache", "temp"):
            self.assertTrue((self.root / "local" / name).is_dir())
        self.copy.write_bytes(b"work in progress")
        self.start()
        self.assertEqual(self.copy.read_bytes(), b"work in progress")
        self.assertEqual(self.source.read_bytes(), original)

    def test_changed_original(self):
        self.source.write_bytes(b"invalid")
        self.assertNotEqual(self.start(check=False).returncode, 0)
        self.assertFalse(self.copy.exists())
