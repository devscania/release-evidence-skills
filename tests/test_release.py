import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest
from tempfile import TemporaryDirectory

from scripts.check_release import check

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / "examples/held-release.json").read_text())


class ReleaseCheck(unittest.TestCase):
    def setUp(self):
        self.data = copy.deepcopy(BASE)

    def test_failure_blocks_release(self):
        self.assertEqual(check(self.data), ("hold", ["browser smoke test: failed", "image runtime: skipped"]))

    def test_skipped_is_not_verified(self):
        self.data["required"] = ["image runtime"]
        self.assertEqual(check(self.data)[0], "not verified")

    def test_pass(self):
        self.data["required"] = ["unit tests"]
        self.assertEqual(check(self.data), ("ship recommended", []))

    def test_other_candidate_is_not_verified(self):
        self.data["required"] = ["unit tests"]
        self.data["evidence"]["unit tests"]["candidate"] = "2" * 40
        self.assertEqual(check(self.data)[0], "not verified")

    def test_missing_is_not_verified(self):
        del self.data["evidence"]["unit tests"]
        self.data["required"] = ["unit tests"]
        self.assertEqual(check(self.data)[0], "not verified")

    def test_pass_without_source_is_invalid(self):
        del self.data["evidence"]["unit tests"]["source"]
        with self.assertRaisesRegex(ValueError, "source"):
            check(self.data)

    def test_bad_status_is_invalid(self):
        self.data["evidence"]["image runtime"]["result"] = []
        with self.assertRaisesRegex(ValueError, "result"):
            check(self.data)

    def test_duplicate_json_key_exits_two(self):
        with TemporaryDirectory() as directory:
            f = Path(directory) / "bad.json"
            f.write_text('{"version": 1, "version": 1}')
            result = subprocess.run([sys.executable, str(ROOT / "scripts/check_release.py"), str(f)],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn("duplicate JSON field", result.stderr)

    def test_example_cli_exits_one(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts/check_release.py"),
                                 str(ROOT / "examples/held-release.json")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("image runtime: skipped", result.stdout)
