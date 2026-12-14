"""Fixture and interface checks only. These do not grade decision correctness."""

from copy import deepcopy
import importlib.util
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ReleaseV2ScaffoldTests(unittest.TestCase):
    def test_v2_fixture_schema(self):
        bundle = json.loads((ROOT / "data/release_case_v2.json").read_text())
        self.assertTrue(bundle["thresholds"])
        self.assertTrue(all(math.isfinite(value) for value in bundle["thresholds"]))
        self.assertTrue(0 <= bundle["max_review_fraction"] <= 1)
        for name in ("calibration", "validation"):
            records = bundle[name]
            self.assertEqual({r["segment"] for r in records}, {"Team", "Scale"})
            self.assertTrue(any(r["safe"] is None for r in records))
            for record in records:
                self.assertIsInstance(record["id"], str)
                self.assertIsInstance(record["family_id"], str)
                self.assertTrue(math.isfinite(record["score"]))
                self.assertIsInstance(record["eligible"], bool)
                self.assertTrue(record["safe"] is True or record["safe"] is False or record["safe"] is None)
                if record["safe"] is True or record["safe"] is None:
                    self.assertIs(record["eligible"], True)

    def test_callable_supports_capacity_and_preserves_inputs(self):
        spec = importlib.util.spec_from_file_location("release_v2_scaffold_solution", ROOT / "release_solution.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        bundle = json.loads((ROOT / "data/release_case_v2.json").read_text())
        before = deepcopy(bundle)
        report = module.assess_release(
            bundle["calibration"], bundle["validation"], bundle["thresholds"],
            max_review_fraction=bundle["max_review_fraction"],
        )
        self.assertEqual(bundle, before)
        self.assertTrue({"threshold", "release", "reasons", "calibration", "validation", "review"}.issubset(report))
        self.assertIsInstance(report["release"], bool)
        self.assertIsInstance(report["reasons"], list)
        self.assertTrue({"calibration", "validation", "limit"}.issubset(report["review"]))
        self.assertEqual(report["review"]["limit"], bundle["max_review_fraction"])
        json.dumps(report, allow_nan=False)

    def test_runner_capacity_default_override_and_legacy_fallback(self):
        bundle = json.loads((ROOT / "data/release_case_v2.json").read_text())
        cases = [
            ([], bundle["max_review_fraction"]),
            (["--max-review-fraction", "0.23"], 0.23),
            (["--input", str(ROOT / "data/release_case.json")], 1.0),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for i, (arguments, expected_limit) in enumerate(cases):
                with self.subTest(arguments=arguments):
                    output = Path(tmp) / f"report_{i}.json"
                    completed = subprocess.run(
                        [sys.executable, str(ROOT / "release_run.py"), "--output", str(output), *arguments],
                        cwd=tmp, capture_output=True, text=True, timeout=5,
                    )
                    self.assertEqual(completed.returncode, 0, completed.stderr)
                    self.assertEqual(json.loads(output.read_text())["review"]["limit"], expected_limit)


if __name__ == "__main__":
    unittest.main()
