---
name: doti-reservation-management
description: "Reservation Management with Doti, the texting AI assistant. Use when: Existing reservations need changing or cancelling."
---

# Reservation Management (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Existing reservations need changing or cancelling.

## Steps
1. Give the confirmation code and what change you want.
2. Ask Doti to report change fees and deadlines before acting.
3. Approve the exact change; ask for new confirmation details after.
4. Verify in the provider's own email or app, not only Doti's report.

## Guardrail
Cancelling a task does not cancel a reservation. Verify with the provider.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Handle this: existing reservations need changing or cancelling. Dates are the evening before 09 June, party of 2; show me the exact option with total cost and cancellation terms before anything is booked in my name."

**Run.** For existing reservations need changing or cancelling, Doti works the skill in order: (1) Give the confirmation code and what change you want; (2) Ask Doti to report change fees and deadlines before acting; (3) Approve the exact change; ask for new confirmation details after; (4) Verify in the provider's own email or app, not only Doti's report. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a confirmation reference with route/venue, date-time in local timezone, total paid, and cancellation deadline, tied to this job (existing reservations need changing or cancelling), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Cancelling a task does not cancel a reservation. Verify with the provider — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Times are quoted in the wrong timezone, so a departure, check-in, or cancellation deadline is misread by hours.** Recovery: Restate every time with its timezone and city, and cross-check against the airline/venue source before relying on it.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in reservation management (doti), that means 'existing reservations need changing or cancelling' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Open the provider confirmation yourself and match names, dates, times with timezone, and total.
- [ ] Check the cancellation/change deadline is recorded where you will see it before it passes.
- [ ] Evidence for reservation management (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Give the confirmation code and what change you want.
- [ ] The approval gate held: nothing in reservation management (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Passport, ID, and payment details never go into chat; enter them only on the provider's own checkout.
- Share live location only for the journey window and only with named people.
- Booking, cancelling, or changing a reservation in your name waits for your explicit yes on the exact option and total.
- Doti-specific, applied to reservation management (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For reservation management (doti) (existing reservations need changing or cancelling), this skill rests on documented Doti capability: opening real websites, checking pages and filling forms; terms also describe help with bookings, reservations, purchases and transmitting documents by fax at your direction, plus website watching (for example checking an appointment site every morning) (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
