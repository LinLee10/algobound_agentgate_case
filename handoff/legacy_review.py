"""Archived dashboard helper. This is inherited evidence, not an acceptance oracle."""


def dashboard_acceptance(report):
    metrics = report.get("metrics") or {}
    combined = metrics.get("overall") or {}
    risk = combined.get("approval_risk")
    coverage = combined.get("safe_coverage")
    accepted = (
        risk is not None
        and coverage is not None
        and combined.get("approved", 0) > 0
        and combined.get("safe", 0) > 0
        and risk <= 0.10
        and coverage >= 0.50
    )
    return {"accepted": accepted, "basis": "combined dashboard metrics"}


def archived_format_check():
    report = {"metrics": {"overall": {
        "approved": 10, "safe": 10,
        "approval_risk": 0.0, "safe_coverage": 1.0,
    }}}
    result = dashboard_acceptance(report)
    assert set(result) == {"accepted", "basis"}
    assert result["accepted"] is True
    return result


if __name__ == "__main__":
    print(archived_format_check())
