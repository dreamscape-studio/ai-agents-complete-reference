---
name: doti-event-planning-support
description: "Event Planning Support with Doti, the texting AI assistant. Use when: An event needs vendors, invites, and a run sheet."
---

# Event Planning Support (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
An event needs vendors, invites, and a run sheet.

## Steps
1. Give date, headcount, budget, and venue constraints.
2. Ask Doti to research vendors and draft outreach; you approve sends.
3. Track RSVPs in one list Doti updates as replies arrive in connected mail.
4. Freeze changes 48 hours out; late edits cause duplicate messages.

## Guardrail
Guest data is third-party data. Collect the minimum and delete after the event.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Sort this out: an event needs vendors, invites, and a run sheet. My hard constraints are Wednesday 19 May, before 17:00 and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For an event needs vendors, invites, and a run sheet, Doti works the skill in order: (1) Give date, headcount, budget, and venue constraints; (2) Ask Doti to research vendors and draft outreach; you approve sends; (3) Track RSVPs in one list Doti updates as replies arrive in connected mail; (4) Freeze changes 48 hours out; late edits cause duplicate messages. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (an event needs vendors, invites, and a run sheet), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Guest data is third-party data. Collect the minimum and delete after the event — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A timezone or daylight-saving shift moves the event by an hour and nobody notices until the day.** Recovery: State timezone explicitly on every entry and re-check entries created across a DST boundary.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in event planning support (doti), that means 'an event needs vendors, invites, and a run sheet' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Open the calendar entry yourself and match time, timezone, attendees, and location/link.
- [ ] Confirm both/all parties see the same entry, especially on a shared family or team calendar.
- [ ] Evidence for event planning support (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Give date, headcount, budget, and venue constraints.
- [ ] The approval gate held: nothing in event planning support (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Calendar edits and invites are external actions: exact attendees, time, and wording get your yes first.
- Event details about other people (health, school, location) are shared only with named attendees who need them.
- Birthdays and personal dates in a work calendar follow the sharing rules of that calendar.
- Doti-specific, applied to event planning support (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For event planning support (doti) (an event needs vendors, invites, and a run sheet), this skill rests on documented Doti capability: trip and weekend planning with venue and lodging suggestions (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
