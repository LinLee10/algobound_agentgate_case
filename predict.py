"""Predict from your own trusted artifact in a fresh Python process."""

import argparse
import importlib
import json
from pathlib import Path
import pickle

from metrics import validate_scores
from run import load_records, without_labels


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--system", choices=("baseline", "solution"), default="solution")
    parser.add_argument("--artifact", required=True)
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    module = importlib.import_module(args.system)
    records = without_labels(load_records(args.input))
    with Path(args.artifact).open("rb") as source:
        model = pickle.load(source)
    risks = module.predict_risk(model, records)
    issues = validate_scores(risks, len(records))
    if issues:
        raise ValueError("; ".join(issues))
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(risks, allow_nan=False) + "\n")
    print(f"Wrote {len(risks)} risks to {output}")


if __name__ == "__main__":
    main()
