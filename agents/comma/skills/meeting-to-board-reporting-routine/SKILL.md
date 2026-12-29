---
name: comma-meeting-to-board-reporting-routine
description: "Meeting to Task Board: Reporting Routine for Comma, grounded in documented capabilities checked 2026-12-25."
---

# Meeting to Task Board: Reporting Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for reporting routine work centred on meeting to task board. Documented basis: meeting summaries become tracked tasks with owners. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Meeting types in scope and consent rules
- Owner naming convention
- Due-date defaults per action type
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Convert one meeting and have owners confirm items
2. Chase overdue actions via the board, not new meetings
3. Review completion rate monthly

## Guardrails specific to this skill
- Design against: Action items assigned to people who were not in the room.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Assigning work to other people waits for your review of the list. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Board view with owner-confirmed actions and dates. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Action items assigned to people who were not in the room.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.


## Worked example

**Input.** You message Comma: "Set this up as a persistent task: reporting routine work centred on meeting to task board. One-sentence outcome, deadline Monday 20 September evening, explicit ceiling, and it pauses at needs-review before anything consequential. Show me the brief back before starting."

**Run.** For reporting routine work centred on meeting to task board, Comma works the skill in order: (1) Convert one meeting and have owners confirm items; (2) Chase overdue actions via the board, not new meetings; (3) Review completion rate monthly. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the task record itself: outcome, state (in-progress/needs-review/done), ceiling, deadline with timezone, and the evidence attached at close, tied to this job (reporting routine work centred on meeting to task board), plus a plain statement of anything still open. That matches this skill's evidence bar: Board view with owner-confirmed actions and dates. Check it against the source system, not against Comma's own summary of itself.

## Failure modes and recovery

- **Action items assigned to people who were not in the room — the named risk for meeting to task board: reporting routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A checkpoint summary omits the one decision that was still open, so work resumes on a false premise.** Recovery: Checkpoints list open decisions explicitly, even when the list is 'none'.
- **Two sources disagree (email says one time, calendar another) and the wrong one wins silently.** Recovery: Treat the original source message as truth, flag the conflict, and ask before overwriting either copy.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in meeting to task board: reporting routine, that means 'reporting routine work centred on meeting to task board' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Check the attached evidence at its source (link, diff, receipt), not the task's own summary of itself.
- [ ] Confirm cost/credits used by this task type were recorded against the ceiling.
- [ ] Evidence for meeting to task board: reporting routine is present and checked at the source: Board view with owner-confirmed actions and dates.
- [ ] Inputs for meeting to task board: reporting routine were confirmed before starting, in particular: Meeting types in scope and consent rules.
- [ ] The approval gate held: nothing in meeting to task board: reporting routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Cost per task type is reported during the first two weeks; vague metering is where surprise bills come from.
- Delegation does not delegate accountability: the approval gate for send/book/buy/widen stays with you however the task is routed.
- A standing rule created by one task is reviewed before it governs the next ten.
- Comma-specific, applied to meeting to task board: reporting routine: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.

## Capability grounding

For meeting to task board: reporting routine (reporting routine work centred on meeting to task board), this skill rests on documented Comma capability: meeting recording on Mac with summary tasks, feeding persistent reviewable tasks (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
