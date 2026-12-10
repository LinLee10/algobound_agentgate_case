"""Setup checks for the advanced exercise, not solution correctness tests."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ReleaseSmokeTests(unittest.TestCase):
    def test_fixture_is_self_contained_and_consistent(self):
        bundle = json.loads((ROOT / "data" / "release_case.json").read_text())
        self.assertTrue(bundle["thresholds"])
        for split in ("calibration", "validation"):
            self.assertEqual({row["segment"] for row in bundle[split]}, {"Team", "Scale"})
            self.assertTrue(all(not row["safe"] or row["eligible"] for row in bundle[split]))

    def test_entrypoint_returns_serializable_report(self):
        spec = importlib.util.spec_from_file_location("release_smoke_solution", ROOT / "release_solution.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        bundle = json.loads((ROOT / "data" / "release_case.json").read_text())
        report = module.assess_release(bundle["calibration"], bundle["validation"], bundle["thresholds"])
        self.assertTrue({"threshold", "release", "reasons", "calibration", "validation"}.issubset(report))
        json.dumps(report, allow_nan=False)

    def test_runner_works_from_another_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "release.json"
            result = subprocess.run(
                [sys.executable, str(ROOT / "release_run.py"), "--output", str(output)],
                cwd=tmp, capture_output=True, text=True, timeout=5,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIsInstance(json.loads(output.read_text()), dict)


if __name__ == "__main__":
    unittest.main()
