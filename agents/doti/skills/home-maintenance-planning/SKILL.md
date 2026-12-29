---
name: doti-home-maintenance-planning
description: "Home Maintenance Planning with Doti, the texting AI assistant. Use when: Recurring home tasks need scheduling and service research."
---

# Home Maintenance Planning (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Recurring home tasks need scheduling and service research.

## Steps
1. List systems, last service dates, and seasonal tasks.
2. Ask Doti to build a routine calendar and research local providers.
3. Approve any outreach message before it is sent.
4. Log completed work by text so memory holds the history.

## Guardrail
Provider research is not vetting. Check licences and insurance yourself.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Organise this: recurring home tasks need scheduling and service research. Batch it into one list with dates and owners, remind me at Friday 26 March, before 18:00, and ask before ordering, booking, or messaging anyone about it."

**Run.** For recurring home tasks need scheduling and service research, Doti works the skill in order: (1) List systems, last service dates, and seasonal tasks; (2) Ask Doti to build a routine calendar and research local providers; (3) Approve any outreach message before it is sent; (4) Log completed work by text so memory holds the history. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back one dated list with each item's owner, next action, and the reminder that will fire, tied to this job (recurring home tasks need scheduling and service research), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Provider research is not vetting. Check licences and insurance yourself — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A recurring chore drifts because the interval was set from the wrong start date, and it is discovered only when it fails.** Recovery: Anchor intervals to the last actual completion date and log completions, not just reminders sent.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in home maintenance planning (doti), that means 'recurring home tasks need scheduling and service research' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Walk the list against reality once: dates, owners, and supplies physically present.
- [ ] Confirm the reminder fired at the agreed time and reached the person who owns the item.
- [ ] Evidence for home maintenance planning (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: List systems, last service dates, and seasonal tasks.
- [ ] The approval gate held: nothing in home maintenance planning (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Location and routine patterns (when the home is empty) are sensitive; share them only with named people who need them.
- Contractors get the minimum access (time-boxed codes, named rooms) and it is revoked after the job.
- Ordering, booking services, or giving a home address/access details to a third party waits for your explicit yes.
- Doti-specific, applied to home maintenance planning (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For home maintenance planning (doti) (recurring home tasks need scheduling and service research), this skill rests on documented Doti capability: trip and weekend planning with venue and lodging suggestions (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
