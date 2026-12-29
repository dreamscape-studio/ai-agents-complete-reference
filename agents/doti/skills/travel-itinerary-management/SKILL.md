---
name: doti-travel-itinerary-management
description: "Travel Itinerary Management with Doti, the texting AI assistant. Use when: A trip is booked and details are scattered."
---

# Travel Itinerary Management (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
A trip is booked and details are scattered.

## Steps
1. Forward confirmations or ask Doti to assemble from connected mail.
2. Ask for a day-by-day text brief with times, addresses, and codes.
3. Set routines for check-in windows and departure reminders.
4. Verify critical times against provider messages, not the summary.

## Guardrail
Itinerary summaries can transpose times. The provider confirmation wins.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Handle this: a trip is booked and details are scattered. Dates are Thursday 09 September evening, party of 2; show me the exact option with total cost and cancellation terms before anything is booked in my name."

**Run.** For a trip is booked and details are scattered, Doti works the skill in order: (1) Forward confirmations or ask Doti to assemble from connected mail; (2) Ask for a day-by-day text brief with times, addresses, and codes; (3) Set routines for check-in windows and departure reminders; (4) Verify critical times against provider messages, not the summary. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a confirmation reference with route/venue, date-time in local timezone, total paid, and cancellation deadline, tied to this job (a trip is booked and details are scattered), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Itinerary summaries can transpose times. The provider confirmation wins — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A delay, gate, or schedule change alert arrives after the decision point it was meant to inform.** Recovery: Set the alert threshold and cadence around your decision points, and verify critical changes directly with the airline or venue.
- **A retry duplicates a send, so the recipient gets the same message twice with slightly different wording.** Recovery: Status first, retry second: check sent items for the original before any resend, and reference the task by name and date.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in travel itinerary management (doti), that means 'a trip is booked and details are scattered' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm names on the booking match ID exactly, letter for letter.
- [ ] Open the provider confirmation yourself and match names, dates, times with timezone, and total.
- [ ] Evidence for travel itinerary management (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Forward confirmations or ask Doti to assemble from connected mail.
- [ ] The approval gate held: nothing in travel itinerary management (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Share live location only for the journey window and only with named people.
- Booking, cancelling, or changing a reservation in your name waits for your explicit yes on the exact option and total.
- Location sharing for a trip stays time-boxed: share the itinerary only with named people and stop sharing after return.
- Doti-specific, applied to travel itinerary management (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Private threads stay private: content from one conversation is never quoted into another without your say-so.

## Capability grounding

For travel itinerary management (doti) (a trip is booked and details are scattered), this skill rests on documented Doti capability: trip and weekend planning with venue and lodging suggestions (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
