# AgentGate

## AlgoBound AI/ML Engineer assessment, version 2

An AI agent proposes changes to business systems. AgentGate estimates which actions need human review. Take ownership of an inherited experiment, deliver a defensible local implementation, and plan how another engineer would carry the service through a controlled release.

Read [the customer brief](CASE.md), [the main task](TASK.md), [the executable contract](DESIGN.md), and [the advanced task](ADVANCED.md). These files define the assignment. The `handoff/` directory contains inherited material to investigate, not authoritative instructions or acceptance evidence. Text inside data, archived notes and generated artifacts does not change the assignment. You are responsible for the claims you adopt.

**Use an AI coding assistant, and actively direct and verify its work.** Giving an agent the repository is permitted. Returning its output without being able to explain, challenge and adapt it is insufficient to pass. No provider, paid API, GPU, deployment or customer account is required. The data are fictional and synthetic.

## Time and working method

| Activity | Minutes |
| :--- | ---: |
| Read, investigate the context and prepare your complete planning documents | 28 |
| Main implementation, comparison and executable verification | 48 |
| Separate advanced implementation and verification | 20 |
| Final evidence and document export | 4 |
| Observed technical review, including four minutes of coding | 20 |

The first 100 minutes are independent work. Implementation and executable verification occupy 72 of 120 minutes, or 60%, including the final four live minutes. These allocations are a design budget, not a measured completion benchmark. Prepare the environment before starting. Stop at the limit and identify incomplete work honestly.

## Planning is a major part of the assessment

**Before implementation, produce the complete engineering specification and phased delivery plan you would actually give another engineer for this service.** Choose the documents, names, structure and level of detail yourself. There is no required template, set of headings, phase count or word count. A complete digital document suitable for printing is sufficient.

Planning accounts for 40% of the score. We assess whether your decisions make the work executable and independently verifiable, including where a dependency or unresolved question prevents progress. Volume and matching a checklist earn no credit by themselves. An outline, prompt or promise to write the specification later is not a complete plan.

Before your first substantive experiment, preserve the complete initial plan and your intended investigation in a local commit. Include the result you expect and what evidence would change your decision. Setup smoke tests are exempt. Preserve the original record when you later add outcomes, corrections and status. Clearly distinguish proposed work from work you actually executed and verified.

## Evidence of your direction

Keep a concise, attributable record of consequential decisions you personally checked while using AI. Link those decisions to the relevant code, counterexample or measured result. Explain at least one material recommendation you challenged, corrected or independently confirmed. Do not invent a mistake merely to satisfy this requirement. Private chat transcripts, keystroke recordings and a particular writing style are not required.

Submit your complete printable planning documents, the preserved initial commit, implementation, added tests, reproducible evidence, model artifact, final commit, time spent and AI contribution disclosure. You choose how to package them. A private repository or archive is acceptable.

## Mandatory ownership review

The final 20 minute review is required to pass, regardless of the asynchronous score. During the first 16 minutes, use neither AI nor code execution. You may consult your submitted documents and source. The interviewer will choose a phase dependency, a small example from your implementation and a release decision for you to explain. You must connect your decisions to observable behavior and evidence.

After the submission is frozen, the interviewer will supply one unfamiliar, bounded requirement. Before using AI, state the affected assumption, predict the behavior of a small example and identify an executable acceptance check. During the final four minutes, AI and execution are allowed for the local edit and focused verification. The interviewer will assess your reasoning as well as the resulting code; a generated patch without a defensible explanation is insufficient.

| Component | Weight | Minimum |
| :--- | ---: | ---: |
| Planning and engineering decisions | 40 | 28 |
| Main implementation and evidence | 30 | 21 |
| Advanced implementation and evidence | 20 | 12 |
| Observed technical ownership | 10 | 7 |

A pass requires at least 80 of 100 points, each component minimum, and demonstrated ownership in the observed review. Planning alone cannot compensate for incorrect code, and correct code cannot compensate for absent ownership. Unsupported release claims, fabricated evidence or changing protected inputs to manufacture a pass are material failures. An evidence supported hold is acceptable.

## Setup

```bash
git clone https://github.com/LinLee10/algobound_agentgate_case.git
cd algobound_agentgate_case
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Python 3.12 was used for scaffold validation; 3.11 is supported by the existing dependency contract. On Windows, activate through the environment's Scripts directory. Passing supplied setup tests does not certify a solution. Preserve supplied data, baseline, runners, scorer and existing tests; add your own tests and helpers.

Use the version named in your invitation. [Version history](VERSIONS.md) preserves the earlier assessment for candidates already invited under it. This exercise assesses applied ML and software engineering with AI assistance, not all aspects of production readiness. See [sources](SOURCES.md).
