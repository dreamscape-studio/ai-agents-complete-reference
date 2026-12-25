---
name: fambot-field-trip-preparation
description: Field Trip Preparation for parents using Fambot's evening text plan and school-email triage. Use when a field trip combines a slip, a payment, a packed lunch, and an early arrival.
---

# Field Trip Preparation

[Fambot overview](../../README.md) | [Skills index](../README.md)

> Skill for parents using Fambot, the family-logistics assistant that reads connected email and calendar and texts an evening plan. Original MIT writing; documented capabilities are vendor claims, unconfirmed items are NOT VERIFIED.

## When to use
Use this when a field trip combines a slip, a payment, a packed lunch, and an early arrival.

## Steps
1. List every component the email requires, not just the permission slip
2. Confirm payment method and amount; parents pay, Fambot does not
3. Pack lunch and clothing the evening before against the trip's rules
4. Note return time and whether pickup differs from a normal day

## Fambot grounding
- The documented core is the evening text plan, school-email extraction, key dates ready to add, tomorrow and week-ahead views, check-off and assignment, schedule-change push, and a shared account for both parents.
- Gmail and Google Calendar are the documented integrations today; Apple Calendar, Outlook, iCloud, and WhatsApp availability for a new user is NOT VERIFIED.
- Fambot states it does not send email or edit calendars without permission, so signing, sending, paying, and confirming stay with the parent.

## Verify
- Spot-check the highest-stakes item against the source email or calendar event.
- Confirm both parents see the same plan and that ownership is a name, not "us".
- Log misses and false alarms with dates during beta instead of relying on memory.

## Watch out
Signing the slip and missing the packed-lunch requirement. If this pattern repeats, record it in a missed-item or false-alarm log and report it as beta feedback with the source example.

## Done when
The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.


## Worked example

**Input.** You message Fambot: "Keep on top of this: a field trip combines a slip, a payment, a packed lunch, and an early arrival. Surface it in the evening plan with a named owner and the due date; the signing/paying/sending itself stays with me. Flag it again the evening before it is due (Wednesday 10 February at 13:15)."

**Run.** For a field trip combines a slip, a payment, a packed lunch, and an early arrival, Fambot works the skill in order: (1) List every component the email requires, not just the permission slip; (2) Confirm payment method and amount; parents pay, Fambot does not; (3) Pack lunch and clothing the evening before against the trip's rules; (4) Note return time and whether pickup differs from a normal day. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the item in the shared plan with child, due date, named owner, and where the physical copy or kit actually is, tied to this job (a field trip combines a slip, a payment, a packed lunch, and an early arrival), plus a plain statement of anything still open. That matches this skill's evidence bar: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.

## Failure modes and recovery

- **Signing the slip and missing the packed-lunch requirement — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A false alarm or duplicate trains both parents to ignore the plan, and a real deadline is then missed.** Recovery: Log false alarms and duplicates with dates, tune the digest, and report repeat extraction errors as beta feedback with the source example.
- **The cheapest option hides a non-refundable fare, a long layover, or a baggage fee that changes the real comparison.** Recovery: Compare on total cost plus terms (refund, bags, layover), and require those three fields in every option shown.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in field trip preparation, that means 'a field trip combines a slip, a payment, a packed lunch, and an early arrival' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Confirm both parents see the same plan and ownership is a name, not 'us'.
- [ ] Confirm the physical item (slip, kit, costume) is staged where the plan says it is.
- [ ] Evidence for field trip preparation is present and checked at the source: The item is owned, staged or submitted as needed, verified against its source, and visible to both parents in the shared plan.
- [ ] The opening step actually happened, not just the reminder: List every component the email requires, not just the permission slip.
- [ ] The approval gate held: nothing in field trip preparation was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Shared-plan visibility is for named caregivers only; do not forward children's details to wider groups.
- Custody or pickup-authorisation changes are confirmed by the parent directly with the school, not via the plan.
- Children's school and routine data is sensitive: connect the minimum mailbox/calendar scope and review retention and subprocessors.
- Fambot-specific, applied to field trip preparation: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- Passport, ID, and payment details never go into chat; enter them only on the provider's own checkout.

## Capability grounding

For field trip preparation (a field trip combines a slip, a payment, a packed lunch, and an early arrival), this skill rests on documented Fambot capability: extracting permission slips, RSVPs, sign-up deadlines, early dismissal, theme days and what to wear/bring from school email (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*
