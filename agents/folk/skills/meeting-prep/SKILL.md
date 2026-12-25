---
name: meeting-prep
description: "Meeting Prep skill."
---

# Meeting prep skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

A short brief before each meeting: attendees, purpose, open items.

## Folk-specific setup

Connect calendar; ask for prep lead time, source limits (calendar + notes you provide), and question suggestions.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Meeting-joining/notetaking availability is NOT VERIFIED today; do not assume recording consent.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Sort this out: a short brief before each meeting: attendees, purpose, open items. My hard constraints are Saturday 20 February evening and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For a short brief before each meeting: attendees, purpose, open items, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (a short brief before each meeting: attendees, purpose, open items), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Meeting-joining/notetaking availability is NOT VERIFIED today; do not assume recording consent — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **An invite goes to the wrong person with a similar name, leaking details and missing the real attendee.** Recovery: Confirm full name and address/domain of every attendee before sending; draft invites for review in the first weeks.
- **Proactive messages arrive inside quiet hours or after a stop request.** Recovery: Restate quiet hours and the stop word in-thread, pause the routine, and check channel settings before resuming.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in meeting prep, that means 'a short brief before each meeting: attendees, purpose, open items' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm reminders fire at the lead time you actually need, in your timezone.
- [ ] Open the calendar entry yourself and match time, timezone, attendees, and location/link.
- [ ] Evidence for meeting prep is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for meeting prep were confirmed before starting, in particular: Connect calendar; ask for prep lead time, source limits (calendar + notes you provide), and question suggestions.
- [ ] The approval gate held: nothing in meeting prep was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Event details about other people (health, school, location) are shared only with named attendees who need them.
- Birthdays and personal dates in a work calendar follow the sharing rules of that calendar.
- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.
- Folk-specific, applied to meeting prep: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.

## Capability grounding

For meeting prep (a short brief before each meeting: attendees, purpose, open items), this skill rests on documented Folk capability: flight and price tracking, restaurant booking, meeting notes, email drafting with approval before sending, subscription and money watching, group-plan coordination, and code changes with pull requests, as reported earlier in 2026 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). That capability was reported earlier in 2026 and is NOT VERIFIED for a new Folk account today; test 'a short brief before each meeting: attendees, purpose, open items' with a low-stakes run before relying on it.
