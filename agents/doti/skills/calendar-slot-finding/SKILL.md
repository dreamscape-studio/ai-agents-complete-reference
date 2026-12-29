---
name: doti-calendar-slot-finding
description: "Calendar Slot Finding with Doti, the texting AI assistant. Use when: You need meeting time with a named person."
---

# Calendar Slot Finding (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You need meeting time with a named person.

## Steps
1. Give duration, date range, your working hours, and time zone.
2. Ask for the best two options first; approve before any invite is sent.
3. Confirm attendee email addresses character by character.
4. Ask whether a meeting link is attached, and which service provides it.

## Guardrail
An invite sent to the wrong address leaks your schedule. Approval first, always, early on.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Sort this out: you need meeting time with a named person. My hard constraints are Tuesday 09 February at 15:00 and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For you need meeting time with a named person, Doti works the skill in order: (1) Give duration, date range, your working hours, and time zone; (2) Ask for the best two options first; approve before any invite is sent; (3) Confirm attendee email addresses character by character; (4) Ask whether a meeting link is attached, and which service provides it. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (you need meeting time with a named person), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **An invite sent to the wrong address leaks your schedule. Approval first, always, early on — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A timezone or daylight-saving shift moves the event by an hour and nobody notices until the day.** Recovery: State timezone explicitly on every entry and re-check entries created across a DST boundary.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in calendar slot finding (doti), that means 'you need meeting time with a named person' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Open the calendar entry yourself and match time, timezone, attendees, and location/link.
- [ ] Confirm both/all parties see the same entry, especially on a shared family or team calendar.
- [ ] Evidence for calendar slot finding (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Give duration, date range, your working hours, and time zone.
- [ ] The approval gate held: nothing in calendar slot finding (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.
- Declining or moving someone else's meeting is communicated, never done silently.
- Calendar edits and invites are external actions: exact attendees, time, and wording get your yes first.
- Doti-specific, applied to calendar slot finding (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For calendar slot finding (doti) (you need meeting time with a named person), this skill rests on documented Doti capability: finding an open calendar slot with a named person and sending the invite (Google account required) (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
