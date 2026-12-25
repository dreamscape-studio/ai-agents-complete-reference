---
name: comma-file-task-hygiene
description: File Task Hygiene for Comma, centred on file use in tasks.
---

# File Task Hygiene

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for a task producing five versions of the same document. It exists because Comma work is organised around file use in tasks, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around file use in tasks; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce a naming and single-live-copy rule for task outputs. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: editing the wrong version because names differ by final2.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Work this document task: a task producing five versions of the same document. Keep the original untouched, show me the draft or extracted result with its source, and wait for my yes before sending, filing, or overwriting anything. Needed by the evening before 15 September."

**Run.** For a task producing five versions of the same document, Comma works the skill in order: (1) Frame the task around file use in tasks; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce a naming and single-live-copy rule for task outputs. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the draft/output file plus a note of source version, what changed, and where the original still lives, tied to this job (a task producing five versions of the same document), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **Editing the wrong version because names differ by final2 — the named risk for file task hygiene.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Sending/filing goes to the wrong recipient or folder, exposing the document beyond its audience.** Recovery: Confirm exact recipient/folder and sharing settings on the final artifact before the send, not from memory.
- **A vendor or model claim is taken at face value and the workflow is built on a capability that does not exist as described.** Recovery: Verify the decisive claim on the official source or a low-stakes test before building on it; mark the rest NOT VERIFIED.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in file task hygiene, that means 'a task producing five versions of the same document' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Confirm sharing permissions on the final file match the intended audience exactly.
- [ ] Diff or spot-check the output against the source, especially numbers, names, and dates.
- [ ] Evidence for file task hygiene is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for file task hygiene were confirmed before starting, in particular: Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.
- [ ] The approval gate held: nothing in file task hygiene was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Retention: documents the agent created for you are exported to your own storage on a schedule.
- Documents containing IDs, financial, health, or children's details get minimum-necessary sharing and named recipients only.
- Redaction is verified on the final file, not assumed from the draft that requested it.
- Comma-specific, applied to file task hygiene: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- Intermediate state belongs in the task record, visible across devices, not only in one chat thread.

## Capability grounding

For file task hygiene (a task producing five versions of the same document), this skill rests on documented Comma capability: persistent tasks with in-progress, needs-review and done states, plus proactive briefings/routines and event-watching Loops (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
