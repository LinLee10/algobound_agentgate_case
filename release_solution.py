"""Independent action approval exercise. Implement the contract in ADVANCED.md."""


def assess_release(
    calibration: list[dict],
    validation: list[dict],
    thresholds: list[float],
    max_review_fraction: float = 1.0,
) -> dict:
    """Select on calibration, then assess validation with the frozen threshold.

    This runnable placeholder does not solve the exercise. Keep your inference
    independent of saved reports and expected results, and preserve the inputs.
    """
    return {
        "threshold": None,
        "release": False,
        "reasons": ["The advanced exercise has not been implemented."],
        "calibration": {},
        "validation": {},
        "review": {
            "calibration": None,
            "validation": None,
            "limit": max_review_fraction,
        },
    }
