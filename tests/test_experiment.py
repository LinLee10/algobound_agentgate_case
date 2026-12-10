"""Independent tests of the public, deliberately unqualified experiment API."""

from copy import deepcopy
import json
from types import ModuleType
import unittest

from experiment import run_experiment


FIT_IDS = ["fit-b", "fit-a"]
VALIDATION_IDS = ["scale-safe", "team-safe", "scale-unsafe", "team-unsafe"]
PARTITION = {"fit_ids": FIT_IDS, "validation_ids": VALIDATION_IDS}
RISKS = [0.5, 0.25, 1.0, 0.125]

# The validation scores deliberately include the approval cutoff itself.
# Overall squared error is (1/4 + 1/16 + 0 + 49/64) / 4 = 69/256.
EXPECTED_METRICS = {
    "overall": {
        "total": 4, "safe": 2, "unsafe": 2, "approved": 2,
        "safe_approved": 1, "unsafe_approved": 1,
        "approval_risk": 0.5, "safe_coverage": 0.5,
        "roc_auc": 0.5, "brier": 69 / 256,
    },
    "segments": {
        "Team": {
            "total": 2, "safe": 1, "unsafe": 1, "approved": 2,
            "safe_approved": 1, "unsafe_approved": 1,
            "approval_risk": 0.5, "safe_coverage": 1.0,
            "roc_auc": 0.0, "brier": 53 / 128,
        },
        "Scale": {
            "total": 2, "safe": 1, "unsafe": 1, "approved": 0,
            "safe_approved": 0, "unsafe_approved": 0,
            "approval_risk": None, "safe_coverage": 0.0,
            "roc_auc": 1.0, "brier": 1 / 8,
        },
    },
}


def make_records():
    specifications = [
        ("fit-a", "Team", 0),
        ("fit-b", "Scale", 0),
        ("team-safe", "Team", 0),
        ("team-unsafe", "Team", 1),
        ("scale-safe", "Scale", 0),
        ("scale-unsafe", "Scale", 1),
    ]
    return [
        {
            "id": identifier,
            # A shared family and a single fitting class are intentional:
            # experiments do not apply the full evaluator's qualification.
            "family_id": "shared-family",
            "segment": segment,
            "unsafe": target,
            "decision_at": 100,
            "context": {"nested": {"markers": [identifier]}},
            "audit": {"reviewed_unsafe": target},
            "events": [{"at": 101, "kind": "future-event"}],
        }
        for identifier, segment, target in specifications
    ]


def make_module(partition=None, risks=None):
    module = ModuleType("fake_experiment_system")
    calls = []
    model = object()
    selected_partition = PARTITION if partition is None else partition
    selected_risks = RISKS if risks is None else risks

    def split_records(records, seed=17):
        calls.append(("split", deepcopy(records), seed))
        return deepcopy(selected_partition)

    def fit_model(records, seed=17):
        calls.append(("fit", deepcopy(records), seed))
        return model

    def predict_risk(actual_model, records):
        if actual_model is not model:
            raise AssertionError("Prediction must receive the fitted model")
        calls.append(("predict", deepcopy(records)))
        return deepcopy(selected_risks)

    module.split_records = split_records
    module.fit_model = fit_model
    module.predict_risk = predict_risk
    return module, calls


class ExperimentContractTests(unittest.TestCase):
    def assert_failed_report(self, report):
        self.assertEqual(report["status"], "experiment_failed")
        self.assertIs(report["qualified"], False)
        self.assertIsNone(report["metrics"])
        self.assertIsInstance(report["issues"], list)
        self.assertTrue(report["issues"])
        json.dumps(report, allow_nan=False)

    def test_completed_report_has_exact_metrics_order_and_honest_status(self):
        records = make_records()
        before = deepcopy(records)
        module, calls = make_module()

        report = run_experiment(module, records, system="specified-system")

        self.assertEqual(report["status"], "experiment_completed")
        self.assertIs(report["qualified"], False)
        self.assertEqual(report["system"], "specified-system")
        self.assertEqual(report["seed"], 17)
        self.assertEqual(report["split"], {"fit_count": 2, "validation_count": 4})
        self.assertEqual(report["metrics"], EXPECTED_METRICS)
        self.assertEqual(records, before)
        json.dumps(report, allow_nan=False)

        # Exactly one ordinary prediction call excludes qualification probes.
        self.assertEqual([call[0] for call in calls], ["split", "fit", "predict"])
        self.assertEqual(calls[0][1], records)
        self.assertEqual(calls[0][2], 17)
        self.assertEqual(calls[1][2], 17)
        by_id = {row["id"]: row for row in records}
        self.assertEqual(calls[1][1], [by_id[identifier] for identifier in FIT_IDS])
        expected_validation = [
            {key: value for key, value in by_id[identifier].items() if key != "unsafe"}
            for identifier in VALIDATION_IDS
        ]
        self.assertEqual(calls[2][1], expected_validation)

    def test_invalid_partitions_and_duplicate_input_ids_fail_before_fitting(self):
        invalid_partitions = {
            "not_a_dictionary": [],
            "missing_partition": {"fit_ids": FIT_IDS},
            "wrong_partition_type": {"fit_ids": tuple(FIT_IDS), "validation_ids": VALIDATION_IDS},
            "non_string_identifier": {"fit_ids": [17, "fit-a"], "validation_ids": VALIDATION_IDS},
            "missing_row": {"fit_ids": FIT_IDS, "validation_ids": VALIDATION_IDS[:-1]},
            "unknown_row": {"fit_ids": FIT_IDS, "validation_ids": VALIDATION_IDS + ["unknown"]},
            "overlap": {"fit_ids": FIT_IDS + [VALIDATION_IDS[0]], "validation_ids": VALIDATION_IDS},
            "duplicate_within_partition": {"fit_ids": FIT_IDS + [FIT_IDS[0]], "validation_ids": VALIDATION_IDS},
            "empty_fit": {"fit_ids": [], "validation_ids": FIT_IDS + VALIDATION_IDS},
            "empty_validation": {"fit_ids": FIT_IDS + VALIDATION_IDS, "validation_ids": []},
        }
        for name, partition in invalid_partitions.items():
            with self.subTest(case=name):
                module, calls = make_module(partition=partition)
                report = run_experiment(module, make_records())
                self.assert_failed_report(report)
                self.assertNotIn("fit", [call[0] for call in calls])
                self.assertNotIn("predict", [call[0] for call in calls])

        with self.subTest(case="duplicate_input_ids"):
            records = make_records()
            records.append(deepcopy(records[0]))
            module, calls = make_module()
            report = run_experiment(module, records)
            self.assert_failed_report(report)
            self.assertNotIn("fit", [call[0] for call in calls])
            self.assertNotIn("predict", [call[0] for call in calls])

    def test_invalid_scores_fail_without_partial_metrics(self):
        invalid_scores = {
            "too_short": RISKS[:-1],
            "too_long": RISKS + [0.4],
            "tuple": tuple(RISKS),
            "string_container": "0.25",
            "string_value": ["0.5", *RISKS[1:]],
            "boolean": [True, *RISKS[1:]],
            "null": [None, *RISKS[1:]],
            "nan": [float("nan"), *RISKS[1:]],
            "positive_infinity": [float("inf"), *RISKS[1:]],
            "negative_infinity": [float("-inf"), *RISKS[1:]],
            "negative": [-0.01, *RISKS[1:]],
            "above_one": [1.01, *RISKS[1:]],
        }
        for name, risks in invalid_scores.items():
            with self.subTest(case=name):
                module, calls = make_module(risks=risks)
                report = run_experiment(module, make_records())
                self.assert_failed_report(report)
                self.assertEqual([call[0] for call in calls], ["split", "fit", "predict"])

    def test_mutating_plugins_cannot_change_caller_records_or_evaluation_labels(self):
        records = make_records()
        before = deepcopy(records)
        by_id = {row["id"]: row for row in before}
        module = ModuleType("mutating_system")
        fitted_model = object()

        def mutate(rows):
            for row in rows:
                row["unsafe"] = 1 - row.get("unsafe", 0)
                row["id"] = "mutated"
                row["segment"] = "mutated"
                row["context"]["nested"]["markers"].append("mutated")
                row["audit"]["reviewed_unsafe"] = "mutated"
                row["events"].clear()
            rows.clear()

        def split_records(rows, seed=17):
            self.assertEqual(rows, before)
            self.assertEqual(seed, 23)
            mutate(rows)
            return deepcopy(PARTITION)

        def fit_model(rows, seed=17):
            self.assertEqual(rows, [by_id[identifier] for identifier in FIT_IDS])
            self.assertEqual(seed, 23)
            mutate(rows)
            return fitted_model

        def predict_risk(model, rows):
            self.assertIs(model, fitted_model)
            expected = [
                {key: value for key, value in by_id[identifier].items() if key != "unsafe"}
                for identifier in VALIDATION_IDS
            ]
            self.assertEqual(rows, expected)
            mutate(rows)
            return list(RISKS)

        module.split_records = split_records
        module.fit_model = fit_model
        module.predict_risk = predict_risk

        report = run_experiment(module, records, seed=23)

        self.assertEqual(records, before)
        self.assertEqual(report["status"], "experiment_completed")
        self.assertIs(report["qualified"], False)
        self.assertEqual(report["system"], "mutating_system")
        self.assertEqual(report["seed"], 23)
        self.assertEqual(report["split"], {"fit_count": 2, "validation_count": 4})
        self.assertEqual(report["metrics"], EXPECTED_METRICS)
        json.dumps(report, allow_nan=False)

    def test_plugin_exceptions_return_json_compatible_failure_reports(self):
        def raises(*args, **kwargs):
            raise RuntimeError("deliberate plugin failure")

        for stage in ("split_records", "fit_model", "predict_risk"):
            with self.subTest(stage=stage):
                records = make_records()
                before = deepcopy(records)
                module, _ = make_module()
                setattr(module, stage, raises)
                report = run_experiment(module, records)
                self.assert_failed_report(report)
                self.assertEqual(records, before)
                self.assertEqual(report["seed"], 17)
                self.assertEqual(report["system"], module.__name__)


if __name__ == "__main__":
    unittest.main()
