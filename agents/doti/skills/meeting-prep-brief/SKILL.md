---
name: doti-meeting-prep-brief
description: "Meeting Prep Brief with Doti, the texting AI assistant. Use when: A meeting is coming and context is scattered in mail and files."
---

# Meeting Prep Brief (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
A meeting is coming and context is scattered in mail and files.

## Steps
1. Ask Doti to pull the thread, related docs, and last decisions into one brief.
2. Require open questions and anything you promised last time.
3. Ask for a three-line version you can read on the way in.
4. After the meeting, text outcomes back so memory stays current.

## Guardrail
Prep briefs summarize other people's words. Check quotes before repeating them.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Sort this out: a meeting is coming and context is scattered in mail and files. My hard constraints are Tuesday 24 August evening and no double-booking against existing commitments; propose options first, and only add or move anything after I confirm."

**Run.** For a meeting is coming and context is scattered in mail and files, Doti works the skill in order: (1) Ask Doti to pull the thread, related docs, and last decisions into one brief; (2) Require open questions and anything you promised last time; (3) Ask for a three-line version you can read on the way in; (4) After the meeting, text outcomes back so memory stays current. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the calendar entry itself, with title, start/end in the right timezone, attendees, and location or link, tied to this job (a meeting is coming and context is scattered in mail and files), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Prep briefs summarize other people's words. Check quotes before repeating them — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Two sources disagree (email says one time, calendar another) and the wrong one wins silently.** Recovery: Treat the original source message as truth, flag the conflict, and ask before overwriting either copy.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in meeting prep brief (doti), that means 'a meeting is coming and context is scattered in mail and files' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm both/all parties see the same entry, especially on a shared family or team calendar.
- [ ] Confirm reminders fire at the lead time you actually need, in your timezone.
- [ ] Evidence for meeting prep brief (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Ask Doti to pull the thread, related docs, and last decisions into one brief.
- [ ] The approval gate held: nothing in meeting prep brief (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Event details about other people (health, school, location) are shared only with named attendees who need them.
- Birthdays and personal dates in a work calendar follow the sharing rules of that calendar.
- Read-only calendar access is enough for planning; write access is granted only when adding entries is the job.
- Doti-specific, applied to meeting prep brief (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.

## Capability grounding

For meeting prep brief (doti) (a meeting is coming and context is scattered in mail and files), this skill rests on documented Doti capability: finding an open calendar slot with a named person and sending the invite (Google account required) (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
