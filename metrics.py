"""Frozen, explicit evaluation denominators. Do not edit for submission."""

from collections import Counter
import math

from sklearn.metrics import roc_auc_score


def validate_scores(risks, expected_count):
    """Return all output validity errors; never discard a prediction."""
    issues = []
    if not isinstance(risks, list):
        return ["predict_risk must return a list"]
    if len(risks) != expected_count:
        issues.append(f"Expected {expected_count} risks, received {len(risks)}")
    for index, risk in enumerate(risks):
        if isinstance(risk, bool) or not isinstance(risk, (int, float)):
            issues.append(f"Risk at index {index} must be a numeric value, not bool")
        elif not 0 <= risk <= 1 or not math.isfinite(risk):
            issues.append(f"Risk at index {index} must be finite and in [0, 1]")
    return issues


def _summarize_group(rows, risks, cutoff):
    labels = [row["unsafe"] for row in rows]
    safe = sum(label == 0 for label in labels)
    approved = [label for label, risk in zip(labels, risks) if risk <= cutoff]
    safe_approved = sum(label == 0 for label in approved)
    unsafe_approved = len(approved) - safe_approved
    return {
        "total": len(rows),
        "safe": safe,
        "unsafe": len(rows) - safe,
        "approved": len(approved),
        "safe_approved": safe_approved,
        "unsafe_approved": unsafe_approved,
        "approval_risk": unsafe_approved / len(approved) if approved else None,
        "safe_coverage": safe_approved / safe if safe else None,
        "roc_auc": float(roc_auc_score(labels, risks)) if len(set(labels)) == 2 else None,
        "brier": sum((risk - label) ** 2 for label, risk in zip(labels, risks)) / len(rows)
        if rows else None,
    }


def summarize(rows, risks, cutoff=0.25):
    """Evaluate all supplied rows; invalid predictions raise ValueError."""
    issues = validate_scores(risks, len(rows))
    if issues:
        raise ValueError("; ".join(issues))
    if isinstance(cutoff, bool) or not isinstance(cutoff, (int, float)) or not 0 <= cutoff <= 1 or not math.isfinite(cutoff):
        raise ValueError("cutoff must be a finite numeric value in [0, 1]")
    segments = {}
    for segment in ("Team", "Scale"):
        selected = [(row, risk) for row, risk in zip(rows, risks) if row["segment"] == segment]
        segments[segment] = _summarize_group(
            [row for row, _ in selected], [risk for _, risk in selected], cutoff
        )
    return {"overall": _summarize_group(rows, risks, cutoff), "segments": segments}


def split_diagnostics(records, split):
    """Inspect the requested partition without changing it."""
    empty = {"fit_ids": [], "validation_ids": [], "fit_count": 0, "validation_count": 0,
             "overlapping_families": [], "held_out_family_fraction": None}
    if not isinstance(split, dict):
        return empty, ["split_records must return a dictionary"], False
    fit_ids = split.get("fit_ids")
    validation_ids = split.get("validation_ids")
    if not isinstance(fit_ids, list) or not isinstance(validation_ids, list):
        return empty, ["Both split partitions must be lists"], False
    if not all(isinstance(value, str) for value in fit_ids + validation_ids):
        return empty, ["Split IDs must be strings"], False
    by_id = {row["id"]: row for row in records}
    diagnostics = dict(empty, fit_ids=fit_ids, validation_ids=validation_ids,
                       fit_count=len(fit_ids), validation_count=len(validation_ids))
    issues = []
    assigned = fit_ids + validation_ids
    if len(by_id) != len(records):
        issues.append("Input IDs are not unique")
    if Counter(assigned) != Counter(by_id.keys()):
        issues.append("Every input ID must occur exactly once across both partitions")
    if not fit_ids or not validation_ids:
        issues.append("Both split partitions must be nonempty")
    usable = not issues
    if not usable:
        return diagnostics, issues, False
    fit_families = {by_id[identifier]["family_id"] for identifier in fit_ids}
    validation_families = {by_id[identifier]["family_id"] for identifier in validation_ids}
    overlap = sorted(fit_families & validation_families)
    fraction = len(validation_families) / len(fit_families | validation_families)
    diagnostics.update(overlapping_families=overlap, held_out_family_fraction=fraction)
    if overlap:
        issues.append(f"Split leaks {len(overlap)} families across fit and validation")
    if not 0.20 <= fraction <= 0.35:
        issues.append("Validation must hold out 20 to 35 percent of families")
    return diagnostics, issues, True
