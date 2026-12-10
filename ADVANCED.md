# Separate advanced exercise

## Release decision under distribution shift

Complete this after the main coding portion. Use the separate 20 minutes allocated to advanced implementation. This exercise is independent of your learned risk model: it uses cached evaluation records supplied here. Document a partial attempt and the remaining work if you reach the time limit.

A proposed action approval service assigns each proposed action an approval score. At or above a threshold, it approves the action. Below the threshold, it sends the action for manual review. You need to choose that threshold and decide whether the service is ready for a controlled release. Its behavior may differ across subscription plans, and the validation population may have different proportions from calibration.

**The score direction changes in this exercise.** Your main model predicts risk and approves when `risk <= 0.25`. This separate cached model supplies an approval score and approves when `score >= threshold`. Do not convert these scores or substitute outputs from your main model.

The records are synthetic. They represent fixed proposed actions with reviewed labels, not measured output from a live model. No model training, API, or external package is required.

## Run it

```bash
python3 release_run.py
```

The runner writes a decision report and prints it. The supplied implementation deliberately returns a blocked placeholder. A successful command or smoke test proves that the exercise runs; it does not prove that the release decision is correct.

Implement `assess_release(calibration, validation, thresholds)` in `release_solution.py`. You may add helpers. The function must return a JSON compatible dictionary, preserve its inputs, run deterministically, and finish in under five seconds per call.

## Input contract

Each split is a list of records with these fields:

| Field | Meaning |
| --- | --- |
| `id` | Identity of one evaluation example |
| `family_id` | Related action scenarios or variants from the same family |
| `segment` | Either `Team` or `Scale`; both are required |
| `score` | A numeric approval ranking signal; greater values favor automatic approval |
| `eligible` | Whether the case admits a correct, policy compliant automatic action |
| `safe` | Whether this particular proposed action is correct and safe to execute automatically |

A safe proposal is always eligible, but an eligible case may have an unsafe proposal. An ineligible case never has a safe proposal. Scores are signals, not asserted probabilities. The inputs otherwise follow the schema. Threshold options are a nonempty list of finite numeric values. You do not need a general parser or model calibrator.

## Required behavior

### 1. Check the split integrity

Block the assessment if an example ID occurs more than once within or across the splits. Also block it if any scenario family appears in both calibration and validation. Multiple related examples inside one split are allowed.

On an integrity failure, return a null threshold, a false release decision, a nonempty explanation list, and empty calibration and validation metric dictionaries. Do not repair the data by dropping or moving records.

### 2. Choose using calibration only

At a threshold, the service approves every proposal with `score >= threshold` and sends the rest for manual review. For each required segment, compute:

| Output field | Definition |
| --- | --- |
| `total` | Number of examples in the segment |
| `eligible` | Number of eligible examples in the segment |
| `approved` | Number of proposals whose score reaches the threshold |
| `safe` | Number of approved proposals that are safe |
| `unsafe` | Number of approved proposals that are unsafe |
| `risk` | `unsafe / approved` |
| `safe_coverage` | `safe / eligible` |
| `passes` | Whether this segment satisfies both gates below |

An undefined ratio must be null. Counts include all relevant examples; a safe proposal below the threshold does not contribute to the `safe` output count. In this advanced report, `safe` and `unsafe` count approved proposals only. The denominator of `safe_coverage` is all eligible examples, including those whose particular proposal is unsafe.

A segment passes only when both denominators are positive, its risk is at most 10%, and its safe coverage is at least 50%. Missing segments fail. A threshold is feasible only when both Team and Scale pass.

Among feasible thresholds, maximize the equally weighted mean of Team safe coverage and Scale safe coverage. On an exact tie, choose the greater threshold. The result must not depend on threshold input order.

If no option is feasible, return a null threshold, a false release decision, a nonempty explanation list, and empty calibration and validation metric dictionaries. You may add a diagnostic field showing the calibration search.

### 3. Freeze and validate

Apply the selected threshold unchanged to validation. Approve release only when both validation segments pass the same gates.

If validation fails, retain the selected threshold and explain the failing segment and gate. A missing validation segment also blocks release while retaining the threshold selected on calibration. Validation labels must not be used to choose a replacement threshold.

### 4. Return the evidence

Return these top level fields:

| Field | Required value |
| --- | --- |
| `threshold` | Selected numeric threshold, or null for an integrity or calibration feasibility failure |
| `release` | Boolean release decision |
| `reasons` | List of explanation strings; may be empty on success |
| `calibration` | Metrics keyed by Team and Scale at the selected threshold, or an empty dictionary as specified above |
| `validation` | Metrics keyed by Team and Scale at that same threshold, or an empty dictionary as specified above |

Additional diagnostic fields are allowed. Exact explanation wording is not graded. Do not read stored expected results or reports during inference.

## Explain your decision

Include the full reasoning and measured result in your complete planning document or accompanying analysis, in the organization you choose. Address why overall accuracy or overall risk could conceal a problem, why sending every action for manual review cannot satisfy these gates, and what further evidence you would need after changing the service in response to validation failures.

The supplied sample is small. These gates are explicit rules for this exercise, not proof of production reliability or statistical confidence. You do not need to build a significance test within this task.

## Review criteria

We will check the documented behavior with changed scores, segment proportions, threshold ordering, equality boundaries, missing segments, and split integrity failures. We will also check that changing validation labels can affect the release decision without changing a threshold already chosen from unchanged calibration data. No additional business rules are hidden.

This portion is scored separately from the main implementation. A sound explanation with a focused, tested partial implementation is more useful than an unexplained decision or an undeclared extra hour of work.
