---
name: comma-meeting-recording-to-actions
description: Meeting Recording to Actions for Comma, centred on Mac meeting recording with summary tasks.
---

# Meeting Recording to Actions

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for a recorded call whose decisions must become owned tasks. It exists because Comma work is organised around Mac meeting recording with summary tasks, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around Mac meeting recording with summary tasks; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce action tasks each with owner, date and a quote-level source note. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: a fluent summary that invents owners for unassigned items.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Sort this out: a recorded call whose decisions must become owned tasks. My hard constraints are Saturday 10 July at 13:45 and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For a recorded call whose decisions must become owned tasks, Comma works the skill in order: (1) Frame the task around Mac meeting recording with summary tasks; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce action tasks each with owner, date and a quote-level source note. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (a recorded call whose decisions must become owned tasks), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **A fluent summary that invents owners for unassigned items — the named risk for meeting recording to actions.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Two sources disagree (email says one time, calendar another) and the wrong one wins silently.** Recovery: Treat the original source message as truth, flag the conflict, and ask before overwriting either copy.
- **A summary drops a clause, number, or deadline that changes the meaning.** Recovery: Spot-check every number, date, and obligation in the summary against the source text.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in meeting recording to actions, that means 'a recorded call whose decisions must become owned tasks' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Confirm both/all parties see the same entry, especially on a shared family or team calendar.
- [ ] Confirm reminders fire at the lead time you actually need, in your timezone.
- [ ] Evidence for meeting recording to actions is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for meeting recording to actions were confirmed before starting, in particular: Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.
- [ ] The approval gate held: nothing in meeting recording to actions was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Event details about other people (health, school, location) are shared only with named attendees who need them.
- Birthdays and personal dates in a work calendar follow the sharing rules of that calendar.
- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.
- Comma-specific, applied to meeting recording to actions: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- Documents containing IDs, financial, health, or children's details get minimum-necessary sharing and named recipients only.

## Capability grounding

For meeting recording to actions (a recorded call whose decisions must become owned tasks), this skill rests on documented Comma capability: meeting recording on Mac with summary tasks, feeding persistent reviewable tasks (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
