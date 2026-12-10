# Part 2: Repair the risk prediction experiment

AgentGate scores a proposed AI agent action before it executes. Higher risk means the action is more likely to require review. An inherited experiment reports strong results, but its exported records contain information from several points in the workflow. Some records are variants of the same underlying scenario.

Your job is to produce a model and an experiment that can support an honest engineering decision. Use an AI coding assistant. The task is bounded to the supplied interfaces and local workflow.

## Required work

1. **Inspect the baseline.** Run it, identify why its reported performance is or is not credible, and connect each material problem to a specific data field, split decision, or measured result. Preserve its output as a diagnostic.
2. **Create a valid family split.** Implement `split_records`. Keep each scenario family wholly within either fitting or validation. Fit all learned transformations and the model using only the fitting partition. Keep the partition fixed while comparing approaches.
3. **Build a legitimate learned model.** Implement `fit_model` and `predict_risk`. Use only information available when the action is proposed. Do not encode identities as predictors or learn from future events, audit outcomes, or the target label during inference. Choose and justify a reasonable model. Algorithm novelty is not required.
4. **Make inference robust.** Support missing context values, unfamiliar categories and event kinds, changed identities, reordered events, and empty prediction batches. Return finite risk scores in the required range. Preserve the input records.
5. **Run one controlled comparison.** Compare two legitimate model or feature choices on the same valid family partition with the same metrics. Change one meaningful component. The deliberately invalid baseline does not count as the valid alternative. Interpret both the useful approvals and unsafe approvals, including differences between segments. A worse result is acceptable when accurately investigated.
6. **Verify the saved artifact.** Save the model, reload it in a fresh Python process with the submitted source and dependencies, and show that it produces the same scores on the same inputs within a small documented numerical tolerance.
7. **Create and execute two original counterexample pairs.** Specify each expected property before running the implementation. One pair must change prohibited information while preserving the permitted decision information. The second must probe a meaningful available signal, missing value, or unfamiliar category. The second pair does not have to change the predicted class. Explain the observed behavior and what it establishes. Expected results must come from the contract or an explicit hypothesis, not from treating your model's output as ground truth.
8. **Update the complete specification.** Record measured results, one substantive limitation, the next bounded phase, and the evidence that phase would require. Include how you checked the AI assistant's contribution.

The [interface contract](DESIGN.md) defines exact behavior and metrics. The supplied runner and baseline provide enough structure to start immediately. You may add an experiment script and helpers in the organization you choose. A large search, additional framework, user interface, network service, or production deployment is outside the interview implementation scope.

## What must remain fixed

Preserve the supplied baseline, data, runner, scorer, and smoke tests. Report a suspected defect with a minimal example for review. Do not improve a score by changing evaluation labels, excluding difficult examples, or altering metric denominators.

Training uses only the records passed into `fit_model`. Prediction uses only the supplied model and prediction records. Do not read data files, saved answers, reports, or external services from these functions. Identifiers support grouping and reporting; they are not features. The public dataset is small, synthetic development material and is not independent production evidence.

There is no required private accuracy target. We assess evaluation validity, implementation behavior, experiments, independent tests, and the evidence behind your conclusions. A high score from unavailable information is not an acceptable result. Referring every action for review must be discussed in terms of lost useful approval coverage.

## Commands

```bash
python run.py --system baseline --output reports/baseline.json --artifact reports/baseline.pkl
python run.py --system solution --output reports/solution.json --artifact reports/solution.pkl
python predict.py --system solution --artifact reports/solution.pkl --input data/development.jsonl --output reports/reloaded_scores.json
python -m unittest discover -s tests -v
```

The prediction command removes target labels before calling the model. Do not use a score on the whole development file as an independent evaluation result: part of that file was used for fitting. Use a chosen input batch to demonstrate artifact behavior and preserve the proper validation report for performance claims.

Stop the main task after its 52 minute allocation and continue to the [separate final exercise](ADVANCED.md). Report partial work accurately.
