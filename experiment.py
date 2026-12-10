"""Reproduce experiment metrics. Use run.py for full qualification."""

import argparse
from collections import Counter
from copy import deepcopy
import importlib
import json
from pathlib import Path

from metrics import summarize, validate_scores
from run import load_records, without_labels


def run_experiment(module, records, seed=17, system=None):
    """Report the requested experiment without asserting evaluation validity."""
    report = {
        "status": "experiment_failed", "qualified": False,
        "system": system or module.__name__, "seed": seed, "cutoff": 0.25,
        "split": {"fit_count": 0, "validation_count": 0},
        "metrics": None, "issues": [],
    }
    try:
        ids = [row["id"] for row in records]
        if not all(isinstance(identifier, str) for identifier in ids):
            raise ValueError("Input IDs must be strings")
        if len(set(ids)) != len(ids):
            raise ValueError("Input IDs must be unique")
        split = module.split_records(deepcopy(records), seed=seed)
        if not isinstance(split, dict):
            raise ValueError("split_records must return a dictionary")
        fit_ids, validation_ids = split.get("fit_ids"), split.get("validation_ids")
        if not isinstance(fit_ids, list) or not isinstance(validation_ids, list):
            raise ValueError("Both split partitions must be lists")
        if not fit_ids or not validation_ids:
            raise ValueError("Both split partitions must be nonempty")
        assigned = fit_ids + validation_ids
        if not all(isinstance(identifier, str) for identifier in assigned):
            raise ValueError("Split IDs must be strings")
        if Counter(assigned) != Counter(ids):
            raise ValueError("Every input ID must occur exactly once across the partitions")
        report["split"] = {"fit_count": len(fit_ids), "validation_count": len(validation_ids)}
        by_id = {row["id"]: row for row in records}
        fit_rows = [by_id[identifier] for identifier in fit_ids]
        validation_rows = [by_id[identifier] for identifier in validation_ids]
        model = module.fit_model(deepcopy(fit_rows), seed=seed)
        risks = module.predict_risk(model, without_labels(validation_rows))
        issues = validate_scores(risks, len(validation_rows))
        if issues:
            raise ValueError("; ".join(issues))
        report["metrics"] = summarize(validation_rows, risks, cutoff=0.25)
        report["status"] = "experiment_completed"
    except Exception as error:
        report["issues"].append(f"{type(error).__name__}: {error}")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--system", choices=("baseline", "solution"), default="baseline")
    parser.add_argument("--data", type=Path,
                        default=Path(__file__).resolve().parent / "data" / "development.jsonl")
    parser.add_argument("--output", type=Path, default=Path("reports") / "experiment.json")
    args = parser.parse_args()
    report = run_experiment(importlib.import_module(args.system), load_records(args.data),
                            seed=17, system=args.system)
    encoded = json.dumps(report, indent=2, allow_nan=False) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")
    print("Report: " + str(args.output))
    return 0 if report["status"] == "experiment_completed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
