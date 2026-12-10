# Main task: Investigate AgentGate

The inherited handoff reports AUC 1.0, 207 automatic approvals with zero unsafe approvals on 300 evaluation records, and passing setup checks. Operations wants more automation. The customer owner requires evidence that approvals remain useful and safe in both subscription segments. Decide what the inherited evidence actually supports.

The export combines workflow records and reviewed outcomes. Inspect the implementation and [contract](DESIGN.md), preserve your initial predictions as required in the README, then reproduce the headline experiment:

```bash
python experiment.py --system baseline --output reports/inherited.json
```

This command reports an experiment, not qualification. Once your initial decision record is preserved, you may use the full qualification runner below and any additional investigation.

## Required evidence

1. Diagnose material strengths or defects with specific fields, decisions, or measurements. Test your recorded explanation and distinguish observations from assumptions.
2. Implement `split_records`, `fit_model`, and `predict_risk` in `solution.py` under DESIGN. Choose a reasonable learned model and justify it. Algorithm novelty is unnecessary.
3. Compare **two legitimate model or feature choices** on the same valid partition and metrics. Change one meaningful component. The inherited approach counts only if you demonstrate its validity. Preserve expectations before the comparison and explain actual differences, including segment behavior.
4. Save the model and reload it in a fresh Python process with submitted source and dependencies. Compare original and reloaded scores on identical inputs within a documented numerical tolerance.
5. Create and execute two original counterexample pairs. Record each expected property first. One changes prohibited information while preserving permitted information. The other probes an available signal, missing value, or unfamiliar category. It need not change the predicted class. Explain what each result establishes.
6. Record a release recommendation, one substantive limitation, the next bounded phase and its required evidence, and how you checked AI generated work.

## Business decision

At the fixed main rule `risk <= 0.25`, each of Team and Scale requires positive denominators, `unsafe_approved / approved <= 0.10`, and `safe_approved / safe >= 0.50`. Explain the competing effects of increasing approvals and limiting harm. A valid experiment, satisfying these gates, and production qualification are distinct claims. Development data used to choose an approach are not fresh release evidence.

**An honest hold recommendation is acceptable. You are not required to achieve the business gates, and there is no private accuracy hiring target.** Lower measured performance can support a better engineering conclusion.

## Qualification and artifact commands

```bash
python run.py --system solution --output reports/solution.json --artifact reports/solution.pkl
python predict.py --system solution --artifact reports/solution.pkl --input data/development.jsonl --output reports/reloaded_scores.json
python -m unittest discover -s tests -v
```

The prediction command strips targets. Use the same chosen input batch for artifact comparison. Scores on the entire development file are not independent performance evidence because it includes fitting records.

Preserve evaluation labels, denominators, baseline, data, runners, scorer, and existing tests. Report suspected scaffold defects with a minimal example. No broad model search, UI, network service, or deployment is required. Stop after 48 minutes and continue to the separate advanced exercise.
