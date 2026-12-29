---
name: doti-memory-correction
description: "Memory Correction with Doti, the texting AI assistant. Use when: Doti remembered something wrong or stale."
---

# Memory Correction (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Doti remembered something wrong or stale.

## Steps
1. Name the wrong fact and the correct fact in one text.
2. Say forget the old, remember the new, and confirm both.
3. Ask Doti to redo any pending task that used the wrong fact.
4. Check the next routine or draft for the old fact resurfacing.

## Guardrail
Persistent memory lasts until deleted or expired. Corrections are maintenance, not complaints.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Set this up carefully: doti remembered something wrong or stale. Show me exactly what will be remembered, who or what can reference it, and how I erase it, before we rely on it. Review together on the evening before 04 April."

**Run.** For doti remembered something wrong or stale, Doti works the skill in order: (1) Name the wrong fact and the correct fact in one text; (2) Say forget the old, remember the new, and confirm both; (3) Ask Doti to redo any pending task that used the wrong fact; (4) Check the next routine or draft for the old fact resurfacing. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a readable memory entry (or character/world definition) you can edit or erase, with its sharing setting visible, tied to this job (doti remembered something wrong or stale), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Persistent memory lasts until deleted or expired. Corrections are maintenance, not complaints — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A wrong or outdated fact is remembered and then confidently resurfaced in later conversations.** Recovery: Correct memory explicitly ('remember X, forget Y'), audit monthly, and treat remembered claims as checkable, not true.
- **Auto-send creep: after several good drafts, a reply goes out unreviewed and says more than you would have.** Recovery: Keep the approval gate explicit and permanent for sending; audit sent items weekly against approved drafts.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in memory correction (doti), that means 'doti remembered something wrong or stale' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Ask what is remembered about the topic and compare it line by line with what you intended.
- [ ] Test erasure on a low-stakes entry and confirm it no longer resurfaces.
- [ ] Evidence for memory correction (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Name the wrong fact and the correct fact in one text.
- [ ] The approval gate held: nothing in memory correction (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Never tell the agent anything you would not want referenced in a group or character chat unless erasure is verified.
- Passwords, codes, IDs, and other people's private details do not belong in memory, stories, or shared items.
- Story/character content stays clearly fictional and never impersonates a real person.
- Doti-specific, applied to memory correction (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.

## Capability grounding

For memory correction (doti) (doti remembered something wrong or stale), this skill rests on documented Doti capability: scheduled routines (for example a 7 AM weekday headline roundup) and persistent memory of preferences, people and projects until deleted or expired (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
