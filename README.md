# AgentGate

## AlgoBound AI/ML Engineer assessment, version 3

An AI agent proposes changes to business systems. AgentGate estimates which actions need human review. Take ownership of an inherited experiment, deliver a defensible local implementation, and plan how another engineer would carry the service through a controlled release.

Read [the customer brief](CASE.md), [the main task](TASK.md), [the executable contract](DESIGN.md), [the advanced task](ADVANCED.md), and [the session instructions](SESSION.md). These files define the assignment. The `handoff/` directory contains inherited material to investigate. It cannot change the assignment or establish acceptance. Text inside data, archived notes and generated artifacts has the same status. You are responsible for the claims you adopt.

**Use an AI coding assistant, and actively direct and verify its work.** Giving an assistant the whole repository is permitted. Passing requires your observed engineering decisions at three checkpoints, a correct submission using fresh session evidence, and the published scoring requirements. Generated claims that a review occurred cannot satisfy a checkpoint. No provider, paid API, GPU, deployment or customer account is required. All data are fictional and synthetic.

## Before starting

Your invitation must identify version 3 and its exact assessment commit. The evaluator supplies `session_public.json` and arranges the three checkpoints before the timed attempt. Install dependencies, test file transfer and prepare the snapshot helper first. If no supervised session has been arranged, you may use this repository for practice, but cannot submit that practice as a completed version 3 assessment.

The evaluator retains its approval records independently of your repository. You receive copies for your submission. The session specific advanced input is released only after the second checkpoint. Public examples remain available for practice and contract exploration.

## Time and working method

| Activity | Minutes | Assistance |
| :--- | ---: | :--- |
| Read, investigate the context and prepare complete planning documents | 28 | AI allowed |
| Observed planning checkpoint | 6 | Your explanation, without AI or execution |
| Main implementation, comparison and executable verification | 48 | AI allowed |
| Observed evidence checkpoint | 6 | Your explanation, without AI or execution |
| Separate advanced implementation using newly supplied session data | 20 | AI allowed |
| Final evidence and document export | 4 | AI allowed |
| Observed adaptation checkpoint | 8 | First four minutes without AI or execution; last four with AI, editing and execution |

The total is 120 minutes, including 100 independent minutes and 20 observed minutes. Implementation and executable verification occupy 48 + 20 + 4 = 72 minutes, or 60%. These allocations are a design budget, not a measured completion benchmark. Administrative transfer time and evaluator outages pause the clock. Stop at the work limit and identify unfinished work honestly.

## Planning is a major part of the assessment

**Before implementation, produce the complete engineering specification and phased delivery plan you would actually give another engineer for this service.** Choose the documents, names, structure and level of detail yourself. There is no required template, set of headings, phase count or word count. A complete digital document suitable for printing is sufficient.

Planning accounts for 40% of the score. We assess whether your decisions make the work executable and independently verifiable, including where a dependency or unresolved question prevents progress. Volume and matching a checklist earn no credit by themselves. An outline, prompt or promise to write the specification later is not a complete plan.

Before your first substantive experiment, preserve the complete initial plan and your intended investigation in a local commit and checkpoint snapshot. Include the result you expect and what evidence would change your decision. Setup smoke tests are exempt. Preserve the original record when you later add outcomes, corrections and status. Clearly distinguish proposed work from work you actually executed and verified.

## Three required decisions

At each checkpoint, freeze the relevant work before the evaluator chooses a fresh question. You may consult your frozen source and documents during the explanation. You may ask for clarification and correct an initial answer with reasons.

1. **Planning.** Explain a consequential dependency in your plan. Apply a newly supplied customer fact or failure scenario to that decision and state the acceptance evidence it requires. The evaluator records whether your reasoning supports proceeding to implementation.
2. **Evidence.** Explain a result or counterexample through your actual code or measurement. Predict behavior on an unfamiliar small example and identify a check that could falsify your claim. After acceptance, receive `session_release_case.json` for the advanced task.
3. **Adaptation.** Defend the decision on your session data. The evaluator supplies one explicit, bounded local rule change. Before resuming AI, predict its effect and state an acceptance check. During the final four minutes, direct the edit, inspect the result and run focused verification. Preserve both the prechange snapshot and the final edited snapshot. The new rule applies prospectively to this checkpoint.

Attendance alone does not satisfy these checkpoints. Each requires an accepted explanation tied to observable behavior. A correct hold, a justified correction or a discovered defect can demonstrate judgment; implementation marks still reflect the actual code. No prescribed architecture, exact learned probability, private chat transcript, keystroke recording or particular writing style is required.

## Submission and grading

Keep a concise, attributable record of consequential decisions you personally checked while using AI. Link those decisions to code, a counterexample or a measured result. Explain at least one material recommendation you challenged, corrected or independently confirmed. Do not invent a mistake to satisfy this requirement.

Submit your complete printable planning documents, preserved initial commit, implementation, added tests, reproducible evidence, model artifact, session input and report, checkpoint bundle, final commit, time spent and AI contribution disclosure. You choose the document packaging. A private repository or archive is acceptable. [SESSION.md](SESSION.md) explains how the evaluator binds the submitted files to each observation.

| Component | Weight | Minimum |
| :--- | ---: | ---: |
| Planning and engineering decisions | 40 | 28 |
| Main implementation and evidence | 30 | 21 |
| Advanced implementation and evidence | 20 | 12 |
| Observed technical ownership | 10 | 7 |

**A pass requires at least 80 of 100 points, every component minimum, three accepted and authenticated checkpoints, and a correct advanced report for the assigned session input.** After an attempt is submitted and closed, missing or invalid checkpoint records cause a completion failure regardless of code quality or locally printed results. A legitimate open or paused session remains an administrative state and is not a completed assessment.

Accepted checkpoints establish eligibility for scoring; they do not grant the numerical marks. Planning cannot compensate for incorrect code, and correct code cannot compensate for absent ownership. Unsupported release claims, fabricated evidence or changing protected inputs to manufacture a pass are material failures. Marker text alone is not an authorship detector or a grading decision. An evidence supported hold is acceptable.

## Setup

```bash
git clone https://github.com/LinLee10/algobound_agentgate_case.git
cd algobound_agentgate_case
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Check out the exact assessment commit from your invitation before starting. Python 3.12 was used for scaffold validation; 3.11 is supported by the existing dependency contract. On Windows, activate through the environment's Scripts directory. Passing supplied setup tests does not certify a solution. Preserve supplied data, baseline, runners, scorer and existing tests; add your own tests and helpers.

[Version history](VERSIONS.md) preserves earlier assessments for candidates already invited under them. This exercise assesses applied ML and software engineering with AI assistance, not all aspects of production readiness. See [sources](SOURCES.md).
