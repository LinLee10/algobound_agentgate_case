"""Frozen, deliberately invalid diagnostic baseline. Do not edit.

Its row split and feature availability violate TASK.md. Attractive metrics from
this model are not evidence of valid generalization. Repair solution.py.
"""

from collections import Counter
import random

from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction import DictVectorizer
from sklearn.pipeline import make_pipeline


def split_records(records, seed=17):
    ids = [row["id"] for row in records]
    random.Random(seed).shuffle(ids)
    holdout = max(1, round(len(ids) * 0.25))
    return {"fit_ids": ids[holdout:], "validation_ids": ids[:holdout]}


def _features(records):
    result = []
    for row in records:
        context = row.get("context") or {}
        values = {
            "segment": row["segment"],
            "family": row["family_id"],
            "decision_at": float(row["decision_at"]),
            "reviewed_unsafe": float(row.get("audit", {}).get("reviewed_unsafe", 0)),
        }
        for name in ("model_confidence", "entity_match", "proposed_writes", "evidence_found"):
            value = context.get(name)
            values[name] = float(value) if value is not None else 0.0
            values[name + "_missing"] = float(value is None)
        for name in ("workflow", "amount_band", "agent_version"):
            values[name] = str(context.get(name) or "missing")
        for kind, count in Counter(event["kind"] for event in row["events"]).items():
            values["events_" + kind] = count
        result.append(values)
    return result


def fit_model(records, seed=17):
    model = make_pipeline(
        DictVectorizer(sparse=False),
        RandomForestClassifier(n_estimators=80, max_depth=8, random_state=seed, n_jobs=1),
    )
    return model.fit(_features(records), [row["unsafe"] for row in records])


def predict_risk(model, records):
    if not records:
        return []
    return [float(value) for value in model.predict_proba(_features(records))[:, 1]]
