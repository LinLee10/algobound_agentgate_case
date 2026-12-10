# AgentGate

## AlgoBound AI/ML engineering assessment

An AI agent proposes changes to business systems. AgentGate estimates which actions need human review. Investigate an inherited experiment, build a defensible model, and specify the complete service delivery plan.

**Use an AI coding assistant.** Arrange access before the session. You own the decisions, code, tests, and claims. Disclose its contribution and one substantive check or correction you made. No particular provider or private conversation transcript is required.

This original case uses fictional, synthetic data and a local CPU. No GPU, paid API, deployment, or customer account is needed.

## Exactly two hours

| Activity | Minutes |
| --- | ---: |
| Read the case, write the complete specification, and record predictions | 28 |
| Main implementation, comparison, and executable checks | 48 |
| Separate advanced implementation | 20 |
| Final evidence and complete document export | 4 |
| Live review, including a final four minute coding change | 20 |

The first 100 minutes are independent work. Implementation and executable verification occupy **72 minutes, exactly 60% of 120 minutes**, including four minutes during the live review. Check setup before the clock starts. This allocation is a planning estimate, not a measured human completion benchmark. Stop at the limit and identify unfinished work.

## Write and print the full specification

**Before implementation, produce the entire readable specification and phased implementation plan. Print out or export the full document itself. A complete digital copy suitable for printing is sufficient.** Choose your own document organization and names. An outline, unfinished template, promised document, or generation prompt is insufficient.

Specify a bounded first version with separate client workspaces, decision time inputs, reviewed labels, repeatable training, scoring, human review, model versions, release qualification, monitoring, and rollback. Managed authentication, workspace identity, object storage, and a job queue already exist. Define their integration contracts; their internal implementation is outside scope. Only the published local coding portion is built today.

Your complete document must cover:

1. Users, observable behavior, goals, assumptions, exclusions, competing objectives, and unacceptable outcomes.
2. Architecture, responsibilities, interfaces, identities, time semantics, workspace isolation, label provenance, feature availability, artifact compatibility, and justified alternatives.
3. Testable failure behavior for missing inputs, unfamiliar categories, inconsistent schemas, stale models, unauthorized access, upstream failure, and uncertain or incomplete evidence.
4. Every phase through qualification, staged rollout, monitoring, and recovery. For each, specify its objective, accepted prerequisites, bounded work, owner, interfaces, outputs, independent checks with expected results, evidence, exit gate, and failure recovery. Identify parallel work and blocked dependencies.
5. Quality, human review capacity, latency, cost, drift, rollback triggers, and how new evidence creates a new model version. Distinguish estimates from measurements.

Make decisions concrete enough for another engineer to implement and verify. State working assumptions and how unresolved questions block dependent work. There is no word count target; complete reasoning matters more than volume.

**Before any substantive model experiment**, record two plausible explanations of the inherited result, one cheap distinguishing test, its predicted observable outcome, and what would falsify your preferred explanation. Also record your first model choice and what evidence would change it. Preserve this initial complete plan and decision record in a local commit. Setup smoke tests are exempt. After implementation, append actual results, surprises, changed decisions, limitations, commands, reviewed commit, and phase status. Distinguish planned, implemented, tested, accepted, and deployed work.

## Implement and submit

Read [TASK.md](TASK.md), [DESIGN.md](DESIGN.md), and [ADVANCED.md](ADVANCED.md). The main interfaces are split, fit, and predict. The final exercise uses independent cached scores and can be completed without finishing the model. Preserve supplied data, baseline, runners, scorer, and tests; add your own tests and helpers.

```bash
git clone https://github.com/LinLee10/algobound_agentgate_case.git
cd algobound_agentgate_case
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The environment was tested with Python 3.12; 3.11 is also supported. On Windows, activate through the environment's Scripts directory. Setup success does not certify the candidate solution.

Return the complete printable documents, preserved initial decision record, code, added tests, reproducible results, model artifact, commit identifier, time spent, and AI disclosure. A private submission is acceptable.

During live review, explain a phase gate, trace your model and comparison, and defend the advanced decision. You will then receive one unfamiliar constraint affecting a small local function. Explain affected assumptions, predict observable behavior, and state a test and acceptance condition before using AI. The final four minutes permit AI assisted editing and one focused executable check. Earlier live discussion uses neither AI nor code execution.

Scoring: specification and phase design 40%, main implementation and evidence 30%, advanced exercise 20%, live explanation 10%. Technical ownership must be demonstrated in the live review; polished unexplained work is insufficient. This assesses applied ML engineering, not complete production readiness. See [SOURCES.md](SOURCES.md).
