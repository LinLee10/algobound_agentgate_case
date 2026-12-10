# Data and interface contract

`unsafe = 1` means the reviewed action requires human review; zero means safe to approve. Labels are synthetic and imperfectly predictable. Risk scores are not automatically calibrated probabilities.

| Field | Permitted use |
| --- | --- |
| `id` | Unique record identity, split selection and reporting only |
| `family_id` | Related scenario identity, grouping and reporting only |
| `segment` | `Team` or `Scale`, available feature and reporting group |
| `decision_at` | Integer decision time, event availability only |
| `context` | Available decision information |
| `events` | Integer `at` and string `kind`; only `at <= decision_at` is available |
| `audit` | Later information, diagnosis only |
| `unsafe` | Fitting and evaluation target, absent at inference |

Context keys are `workflow`, `model_confidence`, `entity_match`, `evidence_found`, `proposed_writes`, `amount_band`, and `agent_version`. Any key or the context itself may be missing or null. Categories may be unfamiliar. Present `proposed_writes` is a nonnegative integer. Event kinds include `retry`, `tool_error`, `evidence_found`, and `note`; new kinds are valid. Event order has no meaning. Other inputs are well formed.

Absolute timestamps are not features. A simultaneous event is available. Changing identities, audit values, or future events while preserving available information must preserve predictions. Translating all timestamps equally must also preserve predictions. These rules apply during fitting and prediction.

## Implement in solution.py

```python
def split_records(records: list[dict], seed: int = 17) -> dict: ...
def fit_model(records: list[dict], seed: int = 17): ...
def predict_risk(model, records: list[dict]) -> list[float]: ...
```

`split_records` returns `fit_ids` and `validation_ids`, both lists. Every input ID appears exactly once across them. Both are nonempty; no family spans both. Hold out 20% to 35% of families on the supplied corpus. The same input and seed reproduce the partition. Checks use at least four families. Choose before fitting and keep fixed during comparison; discuss label balance limitations.

`fit_model` returns a fitted object serializable by the supplied pickle mechanism and reloadable with submitted source and dependencies. Training inputs contain both label classes. Learn transformations and model parameters only from records passed to this function. Set relevant random seeds.

`predict_risk` returns one finite Python numeric score in `[0, 1]` per record in input order; larger means more likely unsafe. Inputs omit the target. Empty input returns `[]`. Predictions repeat for the same artifact and inputs. Runner comparisons use absolute tolerance `1e-12`; fresh process artifact checks allow absolute and relative tolerance `1e-9`. Use only the model and supplied records. These functions must preserve inputs and must not read data files, reports, answers, or external services.

Function budgets on the supplied CPU environment: split five seconds, fit 60 seconds, prediction of 1,000 records five seconds. Function timing excludes process startup, imports, and artifact loading. Private workers allow ten additional seconds for setup and enforce an outer process bound.

## Reports

`experiment.py` reproduces headline metrics without qualification. `run.py` checks partition integrity, prediction validity, availability invariance, and artifact behavior. Its invalid evaluation status must not be presented as success.

Main approvals use `risk <= 0.25`. Report counts and ratios overall and separately for Team and Scale:

| Field | Definition |
| --- | --- |
| `total`, `safe`, `unsafe` | All rows, label zero rows, label one rows |
| `approved` | Rows at or below cutoff |
| `safe_approved`, `unsafe_approved` | Approved rows with labels zero and one |
| `approval_risk` | `unsafe_approved / approved` |
| `safe_coverage` | `safe_approved / safe` |
| `roc_auc` | Ranking discrimination, defined only with both classes |
| `brier` | Mean squared error of risk against the binary target |

Undefined ratios are null. Invalid scores invalidate a report; never drop their rows or call them successful abstentions. The separate advanced exercise has a different score direction and coverage denominator; follow its explicit contract.
