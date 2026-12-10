"""Environment and interface smoke checks. Passing does not certify a solution."""

import importlib
import pickle
import unittest

from metrics import validate_scores
from run import load_records, without_labels


class SetupSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = load_records("data/development.jsonl")

    def test_dependencies_import(self):
        for name in ("sklearn", "numpy", "scipy", "joblib", "threadpoolctl"):
            importlib.import_module(name)

    def test_corpus_shape(self):
        self.assertEqual(len(self.records), len({row["id"] for row in self.records}))
        self.assertEqual({0, 1}, {row["unsafe"] for row in self.records})
        self.assertEqual({"Team", "Scale"}, {row["segment"] for row in self.records})
        self.assertGreaterEqual(len({row["family_id"] for row in self.records}), 100)

    def test_runnable_interfaces_and_pickle(self):
        sample = self.records[:120]
        self.assertEqual({0, 1}, {row["unsafe"] for row in sample})
        for name in ("baseline", "solution"):
            with self.subTest(system=name):
                module = importlib.import_module(name)
                self.assertEqual({"fit_ids", "validation_ids"}, set(module.split_records(sample)))
                model = module.fit_model(sample)
                inputs = without_labels(sample[:10])
                risks = module.predict_risk(model, inputs)
                self.assertEqual([], validate_scores(risks, 10))
                restored = pickle.loads(pickle.dumps(model))
                self.assertEqual(risks, module.predict_risk(restored, inputs))
                self.assertEqual([], module.predict_risk(restored, []))


if __name__ == "__main__":
    unittest.main()
