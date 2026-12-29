---
name: doti-booking-preparation
description: "Booking Preparation with Doti, the texting AI assistant. Use when: Travel, tickets, or reservations with real money attached."
---

# Booking Preparation (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Travel, tickets, or reservations with real money attached.

## Steps
1. Give dates, party, budget ceiling, and cancellation requirements.
2. Ask for options with total price including fees and taxes, not headline price.
3. Approve the exact option, then require a final confirmation text before payment.
4. Save the confirmation details outside the chat thread.

## Guardrail
Non-refundable means non-refundable. Read cancellation terms before approval, not after.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Handle this: travel, tickets, or reservations with real money attached. Dates are the evening before 15 September, party of 4; show me the exact option with total cost and cancellation terms before anything is booked in my name."

**Run.** For travel, tickets, or reservations with real money attached, Doti works the skill in order: (1) Give dates, party, budget ceiling, and cancellation requirements; (2) Ask for options with total price including fees and taxes, not headline price; (3) Approve the exact option, then require a final confirmation text before payment; (4) Save the confirmation details outside the chat thread. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a confirmation reference with route/venue, date-time in local timezone, total paid, and cancellation deadline, tied to this job (travel, tickets, or reservations with real money attached), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Non-refundable means non-refundable. Read cancellation terms before approval, not after — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A delay, gate, or schedule change alert arrives after the decision point it was meant to inform.** Recovery: Set the alert threshold and cadence around your decision points, and verify critical changes directly with the airline or venue.
- **A recurring charge renews during the watch window because the reminder arrived after the billing date.** Recovery: Set the alert at least one billing cycle early and record the cancel-by date, not just the charge date.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in booking preparation (doti), that means 'travel, tickets, or reservations with real money attached' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm names on the booking match ID exactly, letter for letter.
- [ ] Open the provider confirmation yourself and match names, dates, times with timezone, and total.
- [ ] Evidence for booking preparation (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Give dates, party, budget ceiling, and cancellation requirements.
- [ ] The approval gate held: nothing in booking preparation (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Keep your own copies of confirmations outside the agent, so a shutdown or lockout cannot strand a trip.
- Passport, ID, and payment details never go into chat; enter them only on the provider's own checkout.
- Share live location only for the journey window and only with named people.
- Doti-specific, applied to booking preparation (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Read-only money visibility (balances/transactions) must never be widened to moving money without a separate, deliberate decision.

## Capability grounding

For booking preparation (doti) (travel, tickets, or reservations with real money attached), this skill rests on documented Doti capability: opening real websites, checking pages and filling forms; terms also describe help with bookings, reservations, purchases and transmitting documents by fax at your direction, plus website watching (for example checking an appointment site every morning) (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
