---
name: fambot-appointment-calendar-checks
description: Appointment Calendar Checks for parents using Fambot's evening text plan and school-email triage. Use when dentist and doctor appointments sit on the calendar beside school events.
---

# Appointment Calendar Checks

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when dentist and doctor appointments sit on the calendar beside school events.

## Steps
1. Check tomorrow's view for appointments needing forms, cards, or fasting
2. Assign the attending parent and sibling cover explicitly
3. Note arrival time separately from appointment time
4. Add follow-up appointments yourself after the visit

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Assuming a calendar block includes preparation. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Handle this: dentist and doctor appointments sit on the calendar beside school events. Dates are Wednesday 20 January, before 18:00, party of 2; show me the exact option with total cost and cancellation terms before anything is booked in my name."

**Run.** For dentist and doctor appointments sit on the calendar beside school events, Fambot works the skill in order: (1) Check tomorrow's view for appointments needing forms, cards, or fasting; (2) Assign the attending parent and sibling cover explicitly; (3) Note arrival time separately from appointment time; (4) Add follow-up appointments yourself after the visit. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a confirmation reference with route/venue, date-time in local timezone, total paid, and cancellation deadline, tied to this job (dentist and doctor appointments sit on the calendar beside school events), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Assuming a calendar block includes preparation — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **The cheapest option hides a non-refundable fare, a long layover, or a baggage fee that changes the real comparison.** Recovery: Compare on total cost plus terms (refund, bags, layover), and require those three fields in every option shown.
- **Two sources disagree (email says one time, calendar another) and the wrong one wins silently.** Recovery: Treat the original source message as truth, flag the conflict, and ask before overwriting either copy.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in appointment calendar checks, that means 'dentist and doctor appointments sit on the calendar beside school events' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Check the cancellation/change deadline is recorded where you will see it before it passes.
- [ ] Confirm names on the booking match ID exactly, letter for letter.
- [ ] Evidence for appointment calendar checks is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: Check tomorrow's view for appointments needing forms, cards, or fasting.
- [ ] The approval gate held: nothing in appointment calendar checks was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Passport, ID, and payment details never go into chat; enter them only on the provider's own checkout.
- Share live location only for the journey window and only with named people.
- Booking, cancelling, or changing a reservation in your name waits for your explicit yes on the exact option and total.
- Fambot-specific, applied to appointment calendar checks: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.

## Capability grounding

For appointment calendar checks (dentist and doctor appointments sit on the calendar beside school events), this skill rests on documented Fambot capability: key dates surfaced ready to add to calendar in one click, a tomorrow/week-ahead family calendar view with check-off and assignment, and schedule-change detection with push notification; calendar sync/update only with permission (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
