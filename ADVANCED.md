# Separate advanced exercise: Release with unresolved outcomes

After the evidence checkpoint, spend 20 minutes implementing `assess_release(calibration, validation, thresholds, max_review_fraction=1.0)` in `release_solution.py`. Use cached scores independently of your main model. Preserve inputs, return a deterministic JSON compatible dictionary, and finish within five seconds of function execution, excluding setup as defined in DESIGN. No training, API, or new package is needed.

The evaluator supplies a fresh `session_release_case.json` after accepting the evidence checkpoint. It follows the contract below. Submit the actual result for that input as `session_release_report.json`. Public fixtures are practice examples and cannot replace the assigned session input. Input authenticity and report correctness are required independently of any local success message.

Approve when `score >= threshold`. These are approval scores, not the main model's risk scores. Scores are ranking signals, not probabilities.

## Inputs

Each split is a list of records:

| Field | Meaning |
| :--- | :--- |
| `id`, `family_id` | Example identity and related scenario family |
| `segment` | `Team` or `Scale`; both are required |
| `score` | Finite numeric ranking signal favoring approval at greater values |
| `eligible` | Boolean; whether the case admits a correct automatic action |
| `safe` | `true` if this proposal is safe, `false` if unsafe, or `null` if its outcome is unresolved |

Safe implies eligible. An eligible case can contain an unsafe proposal. A null outcome is allowed only when eligible is true. Inputs otherwise follow the schema. Thresholds are a nonempty list of finite numbers. `max_review_fraction` is a finite number in [0, 1]. It applies to the combined volume of both segments. No additional input validation is required.

## Integrity and metrics

Block if any ID repeats within or across splits, or any family appears in both splits. Related examples within one split are allowed. Do not repair integrity failures by dropping or moving records. Unresolved outcomes remain in the data and in all relevant denominators.

For each threshold and required segment, compute:

| Output | Definition |
| :--- | :--- |
| `total`, `eligible` | All examples, all eligible examples |
| `approved` | Proposals with `score >= threshold` |
| `safe`, `unsafe`, `unknown` | Approved proposals whose safe value is true, false, or null |
| `risk_lower` | `unsafe / approved` |
| `risk` | Conservative risk bound: `(unsafe + unknown) / approved` |
| `safe_coverage` | Conservative coverage: `safe / eligible` |
| `safe_coverage_upper` | `(safe + unknown) / eligible` |
| `passes` | Positive approved and eligible denominators, risk at most 10%, and safe coverage at least 50% |

Undefined ratios are null. Missing segments fail. Counts named safe, unsafe, and unknown include approved proposals only. Coverage includes all eligible cases, including unsafe or unresolved proposals. The bounds describe possible outcomes of unresolved records; they are not statistical confidence intervals.

At a threshold, the combined review fraction is `(total - approved) / total`, summing counts across both segments. Every unapproved proposal consumes review capacity, including ineligible cases. A positive total is required, and the fraction must be at most `max_review_fraction`. Review capacity is a separate pooled gate; each segment's `passes` describes only its quality gates.

## Selection and validation

Using calibration only, find thresholds where both segments pass and combined review capacity passes. Maximize the equally weighted mean of conservative safe coverage. On an exact tie choose the greater threshold, regardless of input order.

Freeze that threshold and apply it unchanged to validation. Release only if both validation segments and combined validation review capacity pass. On failure, retain the threshold and explain each failing segment or capacity gate. Never choose a replacement threshold using validation scores or outcomes.

## Required return

Return `threshold`, `release` as a boolean, `reasons` as a list of strings, `calibration`, `validation`, and `review`.

The segment dictionaries are keyed by Team and Scale and contain every metric above at the selected threshold. The review dictionary contains `calibration` and `validation` fractions at that threshold, plus `limit` holding the supplied capacity limit. An undefined review fraction is null.

For integrity failure or no feasible calibration threshold, return a null threshold, false release, nonempty reasons, empty segment dictionaries, and null calibration and validation review fractions. Retain the limit. On successful release, reasons may be empty. Additional diagnostics are allowed; explanation wording is not graded. Do not read stored answers or reports.

With fully observed outcomes and the default capacity limit, the original fields and decision must retain their original behavior. The original fixture remains available as `data/release_case.json`.

```bash
python release_run.py --input session_release_case.json --output session_release_report.json
python release_run.py --output reports/release.json
python release_run.py --input data/release_case.json --output reports/release_legacy.json
```

The default practice fixture is `data/release_case_v2.json`. The runner uses the input's `max_review_fraction` value, or 1.0 when absent. `--max-review-fraction` supports your separate experiments; do not override the assigned session input when producing the required session report. Preserve that input's exact bytes in both final checkpoint snapshots. The starter returns a blocked placeholder; command success is not correctness.

## Brief decision evidence

1. Before the first result, record a release prediction and a check that could disprove it.
2. Report the measured threshold, segment bounds, combined review use, and the decisive gates. Explain why aggregate safety or zero confirmed unsafe approvals may be insufficient.
3. Add and run one original test that isolates a plausible policy error. Record its expected result first. Explain what changes when one approved unresolved outcome becomes confirmed safe or unsafe.
4. Explain why universal manual review is not an automatic solution and what fresh evidence a policy change prompted by validation would require.

Review varies scores, outcomes, proportions, capacity, threshold order, equality boundaries, missing segments, and integrity. There are no hidden business rules. These small synthetic samples and stipulated gates do not establish production reliability. No significance test is required. Stop at the limit and identify unfinished work.
