# Your assessment session

## Purpose

This page describes submission mechanics. It does not prescribe your planning documents. The evaluator observes three substantive decisions under the schedule in [README.md](README.md). A snapshot preserves the exact files under discussion. A signed receipt records the evaluator's acceptance of that checkpoint for this session and those files.

The public helper can copy files and check local consistency. It cannot approve a checkpoint, issue the session input or determine the official outcome. The evaluator checks its own records and retained copies using tools outside your repository.

## Prepare before the clock starts

Receive `session_public.json` from the evaluator. Confirm that it identifies you, the assigned assessment version and commit, and your attempt. Arrange the review connection and file transfer before starting. Use only this issued descriptor for the actual assessment.

Select the files you intend to preserve at each checkpoint. The helper accepts any safe relative file path, so your document names and formats are your choice. Include the full relevant documents and source, not just a summary or a claim about them. Include your added helpers and tests, the evidence being discussed, and the model artifact where relevant. Do not include credentials or unrelated personal files.

The following command illustrates a single document. Replace the example path with your actual filename and repeat `--file` for every selected file:

```bash
python checkpoint.py freeze --source . --bundle checkpoint_bundle --file path/to/your/document.md
```

It prints a snapshot identifier and directory. Files are copied into `checkpoint_bundle/snapshots/<identifier>/files/` and recorded in a manifest. Do not edit the preserved copy. Continue working in your source directory and create a new snapshot for later work. The same filename may have different contents in later snapshots while its original remains preserved.

## Planning and evidence checkpoints

1. At the end of the initial 28 minutes, commit and freeze the complete initial planning documents and prospective investigation. Give the evaluator that snapshot. The evaluator retains its own copy before selecting the question. Preserve any subsequent amendment as a later record; do not rewrite the initial plan.
2. At the end of the 48 minute main implementation period, freeze the main source, relevant helpers and tests, comparison, model artifact and measured evidence. Give the evaluator this new snapshot for the evidence checkpoint.
3. For each accepted checkpoint, retain the evaluator's challenge at `checkpoint_bundle/challenges/plan.json` or `evidence.json` and its receipt at `checkpoint_bundle/receipts/plan.json` or `evidence.json`. The evaluator supplies these files. Editing them cannot create an approval.

If a checkpoint is not accepted, follow the evaluator's disposition. A material unresolved ownership failure does not unlock the next stage. An evaluator outage or inconclusive observation pauses adjudication. The evaluator records the reason, and administrative delays do not consume your work budget.

## Session advanced input

After the evidence checkpoint is accepted, receive `session_release_case.json`. Preserve its exact bytes. It uses the schema, rules and interface already published in [ADVANCED.md](ADVANCED.md). The supplied data and capacity are part of your assigned input; the public practice fixture cannot replace them.

Run the advanced implementation on the assigned input without a capacity override:

```bash
python release_run.py --input session_release_case.json --output session_release_report.json
```

Both files must appear at the root of the prechange and final snapshots. A report generated for a different fixture does not complete this requirement. A correct hold is acceptable and receives the same correctness consideration as a correct release.

## Final adaptation and submission

Freeze the complete work before the last checkpoint. Include your original and revised planning documents, main and advanced implementations, helpers, added tests, model artifact, relevant measured evidence and these four required root files:

```text
solution.py
release_solution.py
session_release_case.json
session_release_report.json
```

For example, the command below selects the four required files. Append `--file` arguments for your documents and other relevant files; these four alone are not the complete deliverable:

```bash
python checkpoint.py freeze --source . --bundle checkpoint_bundle --file solution.py --file release_solution.py --file session_release_case.json --file session_release_report.json
```

After discussing the current decision, the evaluator provides the entire contract for one bounded change. Explain your prediction and check before using AI. The four minute implementation interval then begins. Preserve the original base interface behavior unless the new contract explicitly says otherwise. Keep the session report under the original published policy, and save the adaptation's separate test evidence.

Freeze the final edited work after that interval using the same process and include the changed files and verification evidence. The evaluator's final receipt binds both the prechange snapshot and the accepted final snapshot. Retain the challenge as `checkpoint_bundle/challenges/adaptation.json` and receipt as `checkpoint_bundle/receipts/adaptation.json`.

An optional local check is:

```bash
python checkpoint.py preview --bundle checkpoint_bundle --session session_public.json
```

`LOCAL_CHECK_OK` means only that the supplied copies are locally consistent. The official check uses the evaluator's registered session, accepted records, session input and retained snapshots. A changed helper, descriptor or local success message cannot override it. The evaluator grades the retained final snapshot, not later edits to your working tree.

Submit the complete bundle with your source, evidence, commit identifiers, time spent and AI contribution disclosure through the agreed private channel. After the attempt is submitted and closed, absent or invalid required records cause a completion failure. The evaluator separately assesses code correctness, the session report and the published rubric.
