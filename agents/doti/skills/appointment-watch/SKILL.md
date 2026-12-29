---
name: doti-appointment-watch
description: "Appointment Watch with Doti, the texting AI assistant. Use when: You want an earlier slot on a booking site, the documented web-watch pattern."
---

# Appointment Watch (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You want an earlier slot on a booking site, the documented web-watch pattern.

## Steps
1. Name the site, service, location, and acceptable date/time window.
2. Ask for checks at a stated morning time and a text only if a slot opens.
3. Decide whether Doti may book the slot or only alert you; booking needs your details ready.
4. Stop the watch explicitly once you have an appointment.

## Guardrail
What Doti can do depends on the site. Keep your own manual check as backup for critical appointments.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Handle this: you want an earlier slot on a booking site, the documented web-watch pattern. Dates are the evening before 17 February, party of 2; show me the exact option with total cost and cancellation terms before anything is booked in my name."

**Run.** For you want an earlier slot on a booking site, the documented web-watch pattern, Doti works the skill in order: (1) Name the site, service, location, and acceptable date/time window; (2) Ask for checks at a stated morning time and a text only if a slot opens; (3) Decide whether Doti may book the slot or only alert you; booking needs your details ready; (4) Stop the watch explicitly once you have an appointment. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a confirmation reference with route/venue, date-time in local timezone, total paid, and cancellation deadline, tied to this job (you want an earlier slot on a booking site, the documented web-watch pattern), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **What Doti can do depends on the site. Keep your own manual check as backup for critical appointments — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A delay, gate, or schedule change alert arrives after the decision point it was meant to inform.** Recovery: Set the alert threshold and cadence around your decision points, and verify critical changes directly with the airline or venue.
- **Options are ranked on criteria you never stated, so the 'best' pick optimises the wrong thing.** Recovery: State criteria and weights up front and have the ranking show its scoring against them.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in appointment watch (doti), that means 'you want an earlier slot on a booking site, the documented web-watch pattern' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm names on the booking match ID exactly, letter for letter.
- [ ] Open the provider confirmation yourself and match names, dates, times with timezone, and total.
- [ ] Evidence for appointment watch (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Name the site, service, location, and acceptable date/time window.
- [ ] The approval gate held: nothing in appointment watch (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Keep your own copies of confirmations outside the agent, so a shutdown or lockout cannot strand a trip.
- Passport, ID, and payment details never go into chat; enter them only on the provider's own checkout.
- Share live location only for the journey window and only with named people.
- Doti-specific, applied to appointment watch (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sponsored or affiliate content is labelled as such and never counted as independent evidence.

## Capability grounding

For appointment watch (doti) (you want an earlier slot on a booking site, the documented web-watch pattern), this skill rests on documented Doti capability: opening real websites, checking pages and filling forms; terms also describe help with bookings, reservations, purchases and transmitting documents by fax at your direction, plus website watching (for example checking an appointment site every morning) (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
