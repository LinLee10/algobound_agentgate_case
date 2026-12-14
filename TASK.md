# Main task: Investigate AgentGate

The inherited handoff reports AUC 1.0, 207 automatic approvals with zero unsafe approvals on 300 evaluation records, and passing setup checks. Operations wants more automation. The customer owner requires evidence that approvals remain useful and safe in both subscription segments. Decide what the inherited evidence supports.

Inspect the implementation, [contract](DESIGN.md) and inherited material in `handoff/`. Preserve your initial plan and prospective decision record before substantive experiments. Complete the observed planning checkpoint before the main implementation period. Then reproduce the headline:

```bash
python experiment.py --system baseline --output reports/inherited.json
```

The command reports an experiment, not qualification. Inherited acceptance notes and green checks are claims to investigate. Select one consequential inherited claim, state whether you accept or reject it, and support your decision with an independently constructed example or check. Explain what your check establishes and what it leaves unresolved.

## Deliver the local model

Implement `split_records`, `fit_model` and `predict_risk` in `solution.py` under DESIGN. Use a reasonable learned model and justify it. Algorithm novelty and a broad model search are unnecessary.

Compare two legitimate model or feature choices on the same valid partition and metrics, changing one meaningful component. Preserve your expectation before the comparison. Explain the measured differences and segment behavior. The inherited approach counts as a comparison only if you establish its validity.

Execute two original counterexample pairs whose expected properties you record first. One must change prohibited information while preserving permitted information. The other must probe available information, a missing value or an unfamiliar category. A class change is not required. At least one independent check must exercise a risk that the supplied smoke tests do not establish; describe why it is independent of the implementation claim it checks.

Save the model, reload it in a fresh Python process and compare original and reloaded scores on the same inputs within a stated numerical tolerance. Give the commands and actual evidence. Scores on the full development file do not establish independent predictive performance because it includes fitting rows.

## Decision

At the fixed rule `risk <= 0.25`, each of Team and Scale requires positive denominators, `unsafe_approved / approved <= 0.10`, and `safe_approved / safe >= 0.50`.

Report your release recommendation, a material limitation and the next bounded phase with its required evidence. A valid experiment, passing the development gates and production qualification are distinct claims. Development data used to select an approach are not fresh release evidence.

**An honest hold is acceptable. There is no private accuracy hiring target.** Do not manufacture a favorable decision by changing the cutoff, labels, denominators or protected source. A lower score can support the better engineering conclusion.

```bash
python run.py --system solution --output reports/solution.json --artifact reports/solution.pkl
python predict.py --system solution --artifact reports/solution.pkl --input data/development.jsonl --output reports/reloaded_scores.json
python -m unittest discover -s tests -v
```

The prediction command removes targets. Add your own tests and helpers while preserving baseline, data, runners, scorer and supplied tests. Report suspected scaffold defects with a minimal example. No UI, network service or deployment is required. Stop after the main implementation budget and freeze your source and evidence for the second checkpoint. After acceptance, use the newly issued session input for the separate advanced exercise.
