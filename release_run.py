"""Run the independent action approval exercise with synthetic cached scores."""

import argparse
import importlib
import json
import math
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input", type=Path,
        default=Path(__file__).resolve().parent / "data" / "release_case_v2.json",
        help="Fixture containing calibration, validation, thresholds, and optional review capacity.",
    )
    parser.add_argument(
        "--output", type=Path, default=Path("reports") / "release.json",
        help="Where to write the decision report.",
    )
    parser.add_argument(
        "--max-review-fraction", type=float, default=None,
        help="Override the fixture review capacity with a number in [0, 1].",
    )
    args = parser.parse_args()
    bundle = json.loads(args.input.read_text(encoding="utf-8"))
    limit = bundle.get("max_review_fraction", 1.0) if args.max_review_fraction is None else args.max_review_fraction
    if isinstance(limit, bool) or not isinstance(limit, (int, float)) or not math.isfinite(limit) or not 0 <= limit <= 1:
        parser.error("Review capacity must be a finite number in [0, 1].")
    result = importlib.import_module("release_solution").assess_release(
        bundle["calibration"], bundle["validation"], bundle["thresholds"],
        max_review_fraction=limit,
    )
    encoded = json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")
    print(f"Report: {args.output}")


if __name__ == "__main__":
    main()
