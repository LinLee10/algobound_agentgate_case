# Separate advanced exercise: Release under distribution shift

Spend 20 minutes implementing `assess_release(calibration, validation, thresholds)` in `release_solution.py`. This independent task uses cached scores; your main model is unnecessary. Preserve inputs, return a deterministic JSON compatible dictionary, and finish within five seconds of function execution, excluding setup as described in DESIGN.

**Here approve when `score >= threshold`.** These are approval scores, not the main model's risk scores. Do not convert or replace them. No training, API, or new package is needed.

## Inputs

Each split is a list of records:

| Field | Meaning |
| --- | --- |
| `id`, `family_id` | Example identity and related scenario family |
| `segment` | `Team` or `Scale`; both are required |
| `score` | Numeric ranking signal favoring approval at greater values |
| `eligible` | Whether the case admits a correct automatic action |
| `safe` | Whether this particular proposal is safe to execute |

Safe implies eligible. An eligible case can still contain an unsafe proposal. Inputs otherwise follow the schema. Thresholds are a nonempty list of finite numbers. Scores are not asserted probabilities.

## Rules

First, block if any ID repeats within or across splits, or any family appears in both splits. Related examples within one split are allowed. Do not repair integrity failures by dropping or moving records.

For each threshold and required segment, compute:

| Output | Definition |
| --- | --- |
| `total`, `eligible` | All examples, all eligible examples |
| `approved` | Proposals with `score >= threshold` |
| `safe`, `unsafe` | Approved proposals that are safe or unsafe |
| `risk` | `unsafe / approved` |
| `safe_coverage` | `safe / eligible` |
| `passes` | Positive denominators, risk at most 10%, coverage at least 50% |

Undefined ratios are null. Missing segments fail. Coverage includes **all eligible cases in its denominator**, including cases whose particular proposal is unsafe. Unlike the main report, these `safe` and `unsafe` counts include approved proposals only.

Using calibration only, find thresholds where both segments pass. Maximize the equally weighted mean of their safe coverage. On an exact tie choose the greater threshold, regardless of input order.

Freeze that threshold and apply it unchanged to validation. Release only if both validation segments pass. On validation failure, retain the selected threshold and explain the failing segment and gate. Never choose a replacement threshold using validation labels.

## Required return

Return `threshold`, `release` (boolean), `reasons` (list of strings), `calibration`, and `validation`. The metric dictionaries are keyed by Team and Scale and contain the fields above at the selected threshold.

For integrity failure or no feasible calibration threshold, return a null threshold, false release, nonempty reasons, and two empty metric dictionaries. On successful release, reasons may be empty. Additional diagnostics are allowed; explanation wording is not graded. Do not read stored answers or reports.

```bash
python release_run.py --output reports/release.json
```

The starter returns a blocked placeholder; command success is not correctness. Add focused tests. Review varies scores, proportions, threshold order, equality boundaries, missing segments, integrity, and validation labels. There are no hidden business rules.

Explain your measured decision, how aggregate results can conceal a problem, why universal manual review fails the gates, and what fresh evidence a change prompted by validation would require. These small synthetic samples and stipulated gates do not establish statistical confidence or production reliability. No significance test is required. Report partial work honestly at the time limit.
