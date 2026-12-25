---
name: comma-deadline-timezone-control
description: Deadline and Timezone Control for Comma, centred on tasks across devices and channels.
---

# Deadline and Timezone Control

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for a deadline stated in one timezone, executed in another. It exists because Comma work is organised around tasks across devices and channels, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around tasks across devices and channels; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce a rule that every deadline carries timezone and a confirmation echo. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: a booking for the right hour in the wrong zone.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Sort this out: a deadline stated in one timezone, executed in another. My hard constraints are Thursday 26 August evening and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For a deadline stated in one timezone, executed in another, Comma works the skill in order: (1) Frame the task around tasks across devices and channels; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce a rule that every deadline carries timezone and a confirmation echo. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (a deadline stated in one timezone, executed in another), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **A booking for the right hour in the wrong zone — the named risk for deadline and timezone control.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A timezone or daylight-saving shift moves the event by an hour and nobody notices until the day.** Recovery: State timezone explicitly on every entry and re-check entries created across a DST boundary.
- **Two sources disagree (email says one time, calendar another) and the wrong one wins silently.** Recovery: Treat the original source message as truth, flag the conflict, and ask before overwriting either copy.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in deadline and timezone control, that means 'a deadline stated in one timezone, executed in another' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Open the calendar entry yourself and match time, timezone, attendees, and location/link.
- [ ] Confirm both/all parties see the same entry, especially on a shared family or team calendar.
- [ ] Evidence for deadline and timezone control is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for deadline and timezone control were confirmed before starting, in particular: The outcome in one sentence, plus the deadline with its timezone.
- [ ] The approval gate held: nothing in deadline and timezone control was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Birthdays and personal dates in a work calendar follow the sharing rules of that calendar.
- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.
- Declining or moving someone else's meeting is communicated, never done silently.
- Comma-specific, applied to deadline and timezone control: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.

## Capability grounding

No documented Comma capability in [Capabilities](../../capabilities.md) matches 'a deadline stated in one timezone, executed in another' directly, so treat agent support for this exact workflow as NOT VERIFIED; the safety rules in [Safety and privacy](../../safety-and-privacy.md) still apply. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.
