---
name: doti-weekend-planning
description: "Weekend Planning with Doti, the texting AI assistant. Use when: You want a plan, not a list of options."
---

# Weekend Planning (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You want a plan, not a list of options.

## Steps
1. Give dates, party, budget, energy level, and travel radius.
2. Ask for one recommended plan plus one backup for bad weather.
3. Require booking links and which items need advance tickets.
4. Approve before Doti reserves or messages the group.

## Guardrail
Plans built from web listings go stale. Confirm hours for the anchor activity.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Handle this: you want a plan, not a list of options. Dates are Sunday 21 February at 15:00, party of 2; show me the exact option with total cost and cancellation terms before anything is booked in my name."

**Run.** For you want a plan, not a list of options, Doti works the skill in order: (1) Give dates, party, budget, energy level, and travel radius; (2) Ask for one recommended plan plus one backup for bad weather; (3) Require booking links and which items need advance tickets; (4) Approve before Doti reserves or messages the group. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a confirmation reference with route/venue, date-time in local timezone, total paid, and cancellation deadline, tied to this job (you want a plan, not a list of options), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Plans built from web listings go stale. Confirm hours for the anchor activity — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Times are quoted in the wrong timezone, so a departure, check-in, or cancellation deadline is misread by hours.** Recovery: Restate every time with its timezone and city, and cross-check against the airline/venue source before relying on it.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in weekend planning (doti), that means 'you want a plan, not a list of options' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Open the provider confirmation yourself and match names, dates, times with timezone, and total.
- [ ] Check the cancellation/change deadline is recorded where you will see it before it passes.
- [ ] Evidence for weekend planning (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Give dates, party, budget, energy level, and travel radius.
- [ ] The approval gate held: nothing in weekend planning (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Share live location only for the journey window and only with named people.
- Booking, cancelling, or changing a reservation in your name waits for your explicit yes on the exact option and total.
- Location sharing for a trip stays time-boxed: share the itinerary only with named people and stop sharing after return.
- Doti-specific, applied to weekend planning (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For weekend planning (doti) (you want a plan, not a list of options), this skill rests on documented Doti capability: trip and weekend planning with venue and lodging suggestions (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
