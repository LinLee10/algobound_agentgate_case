"""Run the independent action approval exercise with synthetic cached scores."""

import argparse
import importlib
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input", type=Path,
        default=Path(__file__).resolve().parent / "data" / "release_case.json",
        help="Evaluation fixture containing calibration, validation, and thresholds.",
    )
    parser.add_argument(
        "--output", type=Path, default=Path("reports") / "release.json",
        help="Where to write the decision report.",
    )
    args = parser.parse_args()
    bundle = json.loads(args.input.read_text(encoding="utf-8"))
    result = importlib.import_module("release_solution").assess_release(
        bundle["calibration"], bundle["validation"], bundle["thresholds"]
    )
    encoded = json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")
    print(f"Report: {args.output}")


if __name__ == "__main__":
    main()
