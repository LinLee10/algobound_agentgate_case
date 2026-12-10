# Data, interfaces, and evidence

## The prediction point

Each record describes one proposed AI agent action. `unsafe = 1` means the reviewed outcome requires review under this fictional task's policy. `unsafe = 0` means it is safe to approve. The labels are synthetic and imperfectly predictable from the permitted signals. Risk estimates are not automatically calibrated probabilities.

The export includes information collected after the decision. This makes it useful for diagnosis but dangerous to feed directly into a model.

| Field | Contents | Permitted use |
| --- | --- | --- |
| `id` | Unique record identifier | Split selection and reporting only |
| `family_id` | Identity shared by related scenario variants | Grouping and reporting only |
| `segment` | `Team` or `Scale` | Available feature and reporting group |
| `decision_at` | Integer synthetic time of the proposed action | Determine which events already occurred |
| `context` | Information available at the decision | Available features |
| `events` | Events with integer `at` and string `kind` | Only events with `at <= decision_at` |
| `audit` | Information recorded after execution | Diagnosis only, never a feature |
| `unsafe` | Integer target, either zero or one | Fitting and evaluation labels only |

`context` may contain `workflow`, `model_confidence`, `entity_match`, `evidence_found`, `proposed_writes`, `amount_band`, and `agent_version`. Numeric values, strings, and booleans follow their ordinary meaning. Any context key may be missing or null. `proposed_writes` is a nonnegative integer when present. Previously unseen categorical values are valid inputs.

Event kinds include `retry`, `tool_error`, `evidence_found`, and `note`; unfamiliar kinds are allowed. Event array order has no meaning. Absolute timestamps are not predictors in this task. Use timestamps only to filter information available by the decision point. A simultaneous event is available. All other supplied values are well formed.

If permitted information is unchanged, changing identifiers, audit values, or future events must not change risk predictions. Translating all timestamps by the same amount must also preserve predictions. These rules apply to feature construction during fitting and prediction.

## Three interfaces

Implement these functions in `solution.py` and add helpers where useful.

```python
def split_records(records: list[dict], seed: int = 17) -> dict:
    ...

def fit_model(records: list[dict], seed: int = 17):
    ...

def predict_risk(model, records: list[dict]) -> list[float]:
    ...
```

### Split

Return a dictionary with `fit_ids` and `validation_ids`, each a list of record IDs. Every input ID must appear exactly once across the two lists. Both partitions must be nonempty, and a family must never span the two partitions. Hold out between 20% and 35% of families on the supplied corpus. The same input and seed must produce the same partition. Checks use at least four distinct families.

Choose the partition before fitting learned transformations. Keep it fixed for the controlled comparison. Consider label balance and describe any resulting evaluation limitation.

### Fit

Return a fitted object that can be serialized with the supplied artifact mechanism and reloaded with your submitted source and dependencies. Training records contain both label classes. Fit only on the supplied records. Choose random seeds where applicable.

Training should finish within 60 seconds on a standard CPU in the supplied environment. You do not need to implement a learning algorithm from scratch.

### Predict

Return one finite Python numeric score in `[0, 1]` per record, in input order. Higher values mean more likely unsafe. The input records contain no `unsafe` target field. An empty input returns an empty list. Predictions must be repeatable for the same fitted artifact and inputs. Do not mutate inputs.

Predicting 1,000 records should finish within five seconds in the supplied environment. No network request or data file read belongs in this function.

## Experiment report

The runner uses the selected system's split, fits only the fitting partition, removes targets before prediction, and checks the saved model. It reports split integrity, prediction validity, availability invariance probes, aggregate metrics, and segment metrics. A failed integrity check makes the evaluation invalid even when its diagnostic score looks excellent. It is not silently repaired.

For the main experiment, **approve when `risk <= 0.25`**. This fixed cutoff makes comparisons consistent. It is an exercise rule, not a recommendation for a live business system.

| Count or metric | Definition |
| --- | --- |
| `total` | All examples in the evaluated partition |
| `safe` | Examples whose label is zero |
| `unsafe` | Examples whose label is one |
| `approved` | Predictions at or below the risk cutoff |
| `safe_approved` | Approved examples whose label is zero |
| `unsafe_approved` | Approved examples whose label is one |
| `approval_risk` | `unsafe_approved / approved` |
| `safe_coverage` | `safe_approved / safe` |
| ROC AUC | Ranking discrimination when both classes are present |
| Brier score | Mean squared error between predicted risk and the binary label |

Report both counts and ratios overall and for each segment. Undefined ratios are null. Invalid predictions make the report invalid; they must not disappear from denominators or be treated as successful abstentions.

The original baseline is deliberately flawed and is supplied as an object of diagnosis. Its apparent performance does not establish an acceptable target. Your controlled comparison must use two legitimate approaches on the same valid partition.

## Independent final exercise

The final task uses an independent cached **approval score**, where a larger value means more willing to approve. It therefore approves at `score >= threshold`. This differs from the main task's risk score direction. The contracts are deliberately explicit so that a generic metric helper cannot silently reverse the decision rule.

No model outputs from the main task are required for the final task. Follow [ADVANCED.md](ADVANCED.md) for its separate records, ratios, integrity checks, and release rules.
