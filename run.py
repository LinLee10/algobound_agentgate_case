"""Run the supplied split and model, preserving invalid diagnostics honestly."""

import argparse
from copy import deepcopy
import importlib
import json
from pathlib import Path
import pickle
import time

from metrics import split_diagnostics, summarize, validate_scores


def load_records(path):
    with Path(path).open() as source:
        return [json.loads(line) for line in source if line.strip()]


def without_labels(records):
    return [{key: deepcopy(value) for key, value in row.items() if key != "unsafe"}
            for row in records]


def equal_predictions(left, right):
    if validate_scores(left, len(right)) or validate_scores(right, len(left)):
        return False
    return all(abs(a - b) <= 1e-12 for a, b in zip(left, right))


def availability_checks(module, model, records, expected):
    """Public counterfactual probes; passing these is not proof of all invariance."""
    expected = list(expected)
    variants = {}
    renamed = deepcopy(records)
    families = {family: f"renamed_family_{i}"
                for i, family in enumerate(sorted({row["family_id"] for row in records}))}
    for index, row in enumerate(renamed):
        row["id"] = f"renamed_id_{index}"
        row["family_id"] = families[row["family_id"]]
    variants["renamed_identities"] = renamed
    changed_audit = deepcopy(records)
    for row in changed_audit:
        reviewed = row.get("audit", {}).get("reviewed_unsafe", 0)
        row["audit"] = {"reviewed_unsafe": 0 if reviewed == 1 else 1, "completion": "changed",
                        "reviewed_at": row["decision_at"] + 100, "extra": "unavailable"}
    variants["changed_audit"] = changed_audit
    future = deepcopy(records)
    for row in future:
        row["events"] = [event for event in row["events"] if event["at"] <= row["decision_at"]]
        row["events"].extend([
            {"at": row["decision_at"] + 1000, "kind": "tool_error"},
            {"at": row["decision_at"] + 1001, "kind": "evidence_found"},
        ])
    variants["changed_future_events"] = future
    translated = deepcopy(records)
    for row in translated:
        row["decision_at"] += 1000000
        for event in row["events"]:
            event["at"] += 1000000
    variants["translated_timestamps"] = translated
    reordered = deepcopy(records)
    for row in reordered:
        row["events"].reverse()
    variants["reordered_events"] = reordered
    results = {}
    for name, changed in variants.items():
        before = deepcopy(changed)
        try:
            actual = module.predict_risk(model, changed)
            results[name] = changed == before and equal_predictions(actual, expected)
        except Exception:
            results[name] = False
    return results


def evaluate(module, records, artifact, seed=17, system=None):
    report = {
        "status": "invalid_evaluation", "issues": [],
        "split": {"fit_ids": [], "validation_ids": [], "fit_count": 0,
                  "validation_count": 0, "overlapping_families": []},
        "metrics": None,
        "checks": {"availability_invariance": False, "artifact_reload": False},
        "system": system or module.__name__, "seed": seed,
        "cutoff": 0.25,
    }
    issues = report["issues"]
    split_input = deepcopy(records)
    try:
        split = deepcopy(module.split_records(split_input, seed=seed))
        repeated_input = deepcopy(records)
        repeated = module.split_records(repeated_input, seed=seed)
    except Exception as error:
        issues.append(f"split_records raised {type(error).__name__}: {error}")
        return report
    if split_input != records or repeated_input != records:
        issues.append("split_records mutated its input")
    if split != repeated:
        issues.append("split_records is not repeatable for the same input and seed")
    report["split"], split_issues, usable_split = split_diagnostics(records, split)
    issues.extend(split_issues)
    if not usable_split:
        return report
    by_id = {row["id"]: row for row in records}
    fit_rows = [by_id[identifier] for identifier in split["fit_ids"]]
    validation_rows = [by_id[identifier] for identifier in split["validation_ids"]]
    if len({row["unsafe"] for row in fit_rows}) < 2:
        issues.append("Fit partition must contain both target classes")
        return report
    training_input = deepcopy(fit_rows)
    started = time.perf_counter()
    try:
        model = module.fit_model(training_input, seed=seed)
    except Exception as error:
        issues.append(f"fit_model raised {type(error).__name__}: {error}")
        return report
    training_seconds = time.perf_counter() - started
    if training_input != fit_rows:
        issues.append("fit_model mutated its input")
    if training_seconds > 60:
        issues.append("Training exceeded 60 seconds")
    prediction_input = without_labels(validation_rows)
    before = deepcopy(prediction_input)
    started = time.perf_counter()
    try:
        risks = module.predict_risk(model, prediction_input)
    except Exception as error:
        issues.append(f"predict_risk raised {type(error).__name__}: {error}")
        return report
    prediction_seconds = time.perf_counter() - started
    report["timing_seconds"] = {"fit": training_seconds, "validation_predict": prediction_seconds}
    if prediction_input != before:
        issues.append("predict_risk mutated its input")
    score_issues = validate_scores(risks, len(validation_rows))
    if score_issues:
        issues.extend(score_issues)
        report["invalid_prediction_preview"] = repr(risks)[:1000]
        return report
    risks = list(risks)
    try:
        report["metrics"] = summarize(validation_rows, risks)
    except ValueError as error:
        issues.append(f"Invalid predictions: {error}")
        return report
    artifact = Path(artifact)
    artifact.parent.mkdir(parents=True, exist_ok=True)
    try:
        with artifact.open("wb") as destination:
            pickle.dump(model, destination)
        with artifact.open("rb") as source:
            restored = pickle.load(source)
        restored_input = deepcopy(before)
        restored_risks = module.predict_risk(restored, restored_input)
        report["checks"]["artifact_reload"] = (
            restored_input == before and equal_predictions(restored_risks, risks)
        )
    except Exception as error:
        issues.append(f"Artifact save or reload raised {type(error).__name__}: {error}")
    report["artifact"] = str(artifact)
    if not report["checks"]["artifact_reload"]:
        issues.append("Artifact reload did not preserve predictions")
    report["availability_probes"] = availability_checks(module, model, before, risks)
    report["checks"]["availability_invariance"] = all(report["availability_probes"].values())
    if not report["checks"]["availability_invariance"]:
        failed = [name for name, passed in report["availability_probes"].items() if not passed]
        issues.append("Prediction availability invariance failed: " + ", ".join(failed))
    budget_input = [deepcopy(before[index % len(before)]) for index in range(1000)]
    budget_before = deepcopy(budget_input)
    started = time.perf_counter()
    try:
        budget_risks = module.predict_risk(model, budget_input)
        elapsed = time.perf_counter() - started
        report["timing_seconds"]["predict_1000"] = elapsed
        if elapsed > 5:
            issues.append("Prediction of 1000 rows exceeded 5 seconds")
        if validate_scores(budget_risks, 1000):
            issues.append("Prediction of 1000 rows returned invalid outputs")
        if budget_input != budget_before:
            issues.append("Prediction of 1000 rows mutated its input")
    except Exception as error:
        issues.append(f"Prediction of 1000 rows raised {type(error).__name__}: {error}")
    report["validation_predictions"] = [
        {"id": row["id"], "family_id": row["family_id"], "segment": row["segment"],
         "unsafe": row["unsafe"], "risk": risk}
        for row, risk in zip(validation_rows, risks)
    ]
    if not issues:
        report["status"] = "valid_evaluation"
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--system", choices=("baseline", "solution"), default="solution")
    parser.add_argument("--input", default=Path(__file__).resolve().parent / "data" / "development.jsonl")
    parser.add_argument("--output", default="reports/solution.json")
    parser.add_argument("--artifact", default="reports/solution.pkl")
    parser.add_argument("--seed", type=int, default=17)
    args = parser.parse_args()
    module = importlib.import_module(args.system)
    report = evaluate(module, load_records(args.input), args.artifact, args.seed, args.system)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(report["status"].upper())
    for issue in report["issues"]:
        print("Issue: " + issue)
    print("Report: " + str(output))
    if report["metrics"] is not None:
        print(json.dumps(report["metrics"], indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
