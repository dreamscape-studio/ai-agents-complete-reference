---
name: fambot-holiday-break-transition
description: Holiday Break Transition for parents using Fambot's evening text plan and school-email triage. Use when the last week before a break compresses events, gifts, and travel.
---

# Holiday Break Transition

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when the last week before a break compresses events, gifts, and travel.

## Steps
1. Scan the week-ahead view for every break-related deadline at once
2. Separate school obligations from family travel preparation
3. Note the return-to-school date and anything due that first day back
4. Pause or adjust routines that only apply on school days

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Discovering a return-day project during the break itself. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Handle this: the last week before a break compresses events, gifts, and travel. Dates are Monday 18 October evening, party of 5; show me the exact option with total cost and cancellation terms before anything is booked in my name."

**Run.** For the last week before a break compresses events, gifts, and travel, Fambot works the skill in order: (1) Scan the week-ahead view for every break-related deadline at once; (2) Separate school obligations from family travel preparation; (3) Note the return-to-school date and anything due that first day back; (4) Pause or adjust routines that only apply on school days. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a confirmation reference with route/venue, date-time in local timezone, total paid, and cancellation deadline, tied to this job (the last week before a break compresses events, gifts, and travel), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Discovering a return-day project during the break itself — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A delay, gate, or schedule change alert arrives after the decision point it was meant to inform.** Recovery: Set the alert threshold and cadence around your decision points, and verify critical changes directly with the airline or venue.
- **A false alarm or duplicate trains both parents to ignore the plan, and a real deadline is then missed.** Recovery: Log false alarms and duplicates with dates, tune the digest, and report repeat extraction errors as beta feedback with the source example.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in holiday break transition, that means 'the last week before a break compresses events, gifts, and travel' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm names on the booking match ID exactly, letter for letter.
- [ ] Open the provider confirmation yourself and match names, dates, times with timezone, and total.
- [ ] Evidence for holiday break transition is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Scan the week-ahead view for every break-related deadline at once.
- [ ] The approval gate held: nothing in holiday break transition was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Location sharing for a trip stays time-boxed: share the itinerary only with named people and stop sharing after return.
- Keep your own copies of confirmations outside the agent, so a shutdown or lockout cannot strand a trip.
- Passport, ID, and payment details never go into chat; enter them only on the provider's own checkout.
- Fambot-specific, applied to holiday break transition: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Shared-plan visibility is for named caregivers only; do not forward children's details to wider groups.

## Capability grounding

For holiday break transition (the last week before a break compresses events, gifts, and travel), this skill rests on documented Fambot capability: an evening daily-plan text (what to do, what to bring, what is coming up) with reply-by-text questions, extracting actions from school email and newsletters (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
