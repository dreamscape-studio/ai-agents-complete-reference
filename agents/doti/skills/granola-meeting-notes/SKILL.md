---
name: doti-granola-meeting-notes
description: "Granola Meeting Notes with Doti, the texting AI assistant. Use when: Privacy policy names Granola among possible connected services."
---

# Granola Meeting Notes (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Privacy policy names Granola among possible connected services.

## Steps
1. Confirm availability in the dashboard first.
2. Ask Doti to pull decisions and action items, with owners, from notes.
3. Verify quotes and commitments against your own recollection.
4. Text outcomes back so follow-ups enter routines.

## Guardrail
Meeting notes are other people's words; verify before acting.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Work this document task: privacy policy names Granola among possible connected services. Keep the original untouched, show me the draft or extracted result with its source, and wait for my yes before sending, filing, or overwriting anything. Needed by Monday 08 February at 14:45."

**Run.** For privacy policy names Granola among possible connected services, Doti works the skill in order: (1) Confirm availability in the dashboard first; (2) Ask Doti to pull decisions and action items, with owners, from notes; (3) Verify quotes and commitments against your own recollection; (4) Text outcomes back so follow-ups enter routines. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the draft/output file plus a note of source version, what changed, and where the original still lives, tied to this job (privacy policy names Granola among possible connected services), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Meeting notes are other people's words; verify before acting — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Sending/filing goes to the wrong recipient or folder, exposing the document beyond its audience.** Recovery: Confirm exact recipient/folder and sharing settings on the final artifact before the send, not from memory.
- **An invite goes to the wrong person with a similar name, leaking details and missing the real attendee.** Recovery: Confirm full name and address/domain of every attendee before sending; draft invites for review in the first weeks.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in granola meeting notes (doti), that means 'privacy policy names Granola among possible connected services' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm sharing permissions on the final file match the intended audience exactly.
- [ ] Diff or spot-check the output against the source, especially numbers, names, and dates.
- [ ] Evidence for granola meeting notes (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Confirm availability in the dashboard first.
- [ ] The approval gate held: nothing in granola meeting notes (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Originals are never overwritten by an agent draft; work on copies and keep your own export of anything important.
- Faxing, emailing, or submitting a document is an external action requiring your yes on the exact final version.
- Retention: documents the agent created for you are exported to your own storage on a schedule.
- Doti-specific, applied to granola meeting notes (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Event details about other people (health, school, location) are shared only with named attendees who need them.

## Capability grounding

For granola meeting notes (doti) (privacy policy names Granola among possible connected services), this skill rests on documented Doti capability: finding an open calendar slot with a named person and sending the invite (Google account required) (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
