# AgentGate

## AlgoBound AI/ML engineering assessment

An AI agent proposes changes to business systems. Your team is building a model that estimates which proposed actions need human review. The inherited experiment looks impressive. Your job is to determine whether that result is trustworthy, build a defensible replacement, and document the complete engineering plan.

**Use an AI coding assistant during this assessment.** We expect you to use it for implementation, investigation, tests, or drafting. Choose your preferred tool and arrange access before the session. You are responsible for the decisions, expected results, code, and verification. Explain what the assistant contributed and one substantive way you checked or corrected its work. We do not require a private conversation transcript or a particular paid provider.

This is an original work sample with custom synthetic data. All agents, workflows, outcomes, and organizations in the data are fictional. The implementation runs locally on a CPU. No live model inference, GPU, paid API, service deployment, or client account is needed.

## The session

Allow **100 minutes of independent work followed by a 20 minute live review**. Implementation and executable verification occupy **72 minutes, exactly 60% of the complete two hour session**.

| Work | Minutes |
| --- | ---: |
| Complete specification and phased plan | 24 |
| Main ML implementation, experiment, and tests | 52 |
| Separate difficult final exercise | 20 |
| Record final evidence and output the full documents | 4 |
| Live review | 20 |

Check setup and AI tool access before the clock starts. The allocation is a planning estimate, not a measured human completion benchmark. Stop at the agreed limit and identify incomplete work precisely.

## Part 1: Produce the entire specification and phased plan

**Write the full planning document itself before implementation. Print out or export the complete specification and phased implementation plan in full, and include the full document in your submission. A complete digital copy suitable for printing satisfies this requirement.**

Choose your own document organization and names. The full text must stand on its own. An outline, a list of documents you intend to create, an unfinished template, or a prompt asking an assistant to write the plan does not meet this requirement.

Plan AgentGate as a usable service for reviewing proposed AI agent actions. It must support separate client workspaces, information available at the decision point, reviewed outcome labels, repeatable training, risk scoring, a human review policy, model versions, release evaluation, monitoring, and recovery from a bad model release. Use a deliberately bounded architecture. Specify the complete delivery path while identifying the small portion implemented during this interview.

Your document must make concrete decisions about:

1. **The problem and observable behavior.** Define users, goals, the decision being made, assumptions, constraints, exclusions, and what constitutes a useful or unacceptable outcome.
2. **Architecture and data contracts.** Specify responsibilities, data flow, interfaces, record identity, event time, label provenance, workspace boundaries, feature availability, training, inference, and artifact compatibility. Explain material alternatives and the reasons for your choices.
3. **Invariants and failure behavior.** Address unavailable future information, related scenario families, missing or unfamiliar inputs, stale models, inconsistent schemas, unauthorized data access, uncertain scores, upstream failure, and incomplete evidence. State testable behavior.
4. **The entire phase sequence.** Define every phase from the starting prototype through qualification, rollout, monitoring, and recovery. For each phase, include the objective, entry conditions, accepted dependencies, bounded work, interfaces, outputs, ownership, and handoff.
5. **Acceptance and dependency gates.** Specify checks, expected results, evidence, exit criteria, and what blocks or reverses acceptance. Explain which work can proceed independently and which requires an accepted prerequisite.
6. **Independent verification.** Derive expected outcomes from the requirements. Cover negative cases, invariance checks, regressions, evaluation independence, artifact reload, and validation of the actual integrated version. Explain how you will check AI generated contributions.
7. **Operational decisions.** Explain how quality, human review capacity, latency, cost, and drift will be measured. Define a staged release, monitoring signals, rollback conditions, and how new evidence leads to a new model version. Label estimates and unresolved assumptions.
8. **Execution evidence.** Preserve the initial plan. After coding, record changes, commands, actual results, deviations, limitations, the reviewed commit, and phase status. Distinguish planned, implemented, tested, accepted, and deployed work.

Every proposed phase needs enough technical substance for another engineer to begin it and a reviewer to judge completion. A sequence containing only “plan, build, test” is insufficient. If a decision is unresolved, state a working assumption, the evidence needed to resolve it, and the dependent work that remains blocked.

**Submit the complete readable and printable document, including the full specification and every phase.** There is no word count target. Useful detail and coherent decisions matter more than length. Future production work belongs in the plan; only the bounded implementation below is required during the session.

## Part 2: Build and verify the ML pipeline

The starter supplies data, a deliberately flawed baseline, experiment reporting, and artifact loading. Your implementation has three small interfaces: choose a split, fit a model, and predict risk. The workflow is straightforward; the difficult part is producing evidence that the model learned something available and useful at the decision point.

You must investigate the inherited result, prevent information leakage, keep related examples together, train a reproducible model, handle missing and unfamiliar inputs, save and reload the model, and run one controlled comparison on a valid evaluation partition. You must also create and execute original counterexample pairs that challenge your own implementation.

Read [the main task](TASK.md), [the data and interface contract](DESIGN.md), and the supplied baseline before editing. Preserve the baseline, data, runner, and scorer. Implement your approach in the supplied solution entry point and add helpers or experiments where useful.

```bash
git clone https://github.com/LinLee10/algobound_agentgate_case.git
cd algobound_agentgate_case
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python run.py --system baseline --output reports/baseline.json --artifact reports/baseline.pkl
python run.py --system solution --output reports/solution.json --artifact reports/solution.pkl
```

The dependency set is tested with Python 3.12. Python 3.11 is also within the supported package range. Confirm your environment before the session. On Windows, activate the environment using its Scripts directory.

The setup tests establish that the scaffold runs. They do not certify the correctness of a candidate solution. A strong submission may report a lower score than the inherited experiment if it demonstrates that the original score was invalid.

## Part 3: Complete the separate difficult exercise

Finally, implement [the release decision exercise](ADVANCED.md). It uses an independent set of cached approval scores and reviewed outcomes, so it does not depend on completing your model.

You must select a threshold using calibration data, freeze it, evaluate each required segment on separate validation data, and decide whether the evidence supports release. Aggregate success can conceal a failing segment. Explain what can and cannot be concluded and what evidence is needed after a failed validation result.

```bash
python release_run.py --output reports/release.json
```

## Submission and review

Return the complete planning documents, implementation, added tests, reproducible experiment results, model artifact, commit identifier, actual time spent, and AI tool disclosure. Choose the organization and document names yourself. A private submission is acceptable even though the starter is public.

Be prepared to defend a phase acceptance gate, trace a prediction, explain a controlled comparison, and respond to a small change within the published rules. Producing plausible code or a polished document is insufficient when the claimed behavior cannot be demonstrated.

| Assessment area | Weight |
| --- | ---: |
| Complete specification, phase design, and acceptance reasoning | 40 |
| Main ML implementation, experiment, and verification | 30 |
| Separate final exercise and evaluation judgment | 20 |
| Live explanation and adaptation | 10 |

The assessment measures applied ML, AI system evaluation, and engineering judgment with AI assistance. It does not establish neural model training expertise or production readiness. [SOURCES.md](SOURCES.md) explains the methodological basis and limits.
