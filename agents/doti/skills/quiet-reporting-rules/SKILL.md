---
name: doti-quiet-reporting-rules
description: "Quiet Reporting Rules with Doti, the texting AI assistant. Use when: Doti texts too often, or at the wrong moments."
---

# Quiet Reporting Rules (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Doti texts too often, or at the wrong moments.

## Steps
1. State your quiet hours and what counts as urgent enough to break them.
2. Batch non-urgent results into one daily digest text at a fixed time.
3. Ask for one-line status texts for long tasks instead of progress narration.
4. Test for three days, then adjust; note that enforcement is by instruction, NOT VERIFIED as a hard setting.

## Guardrail
Do not assume a do-not-disturb integration exists; it was not documented. Instruction plus review is the control.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Set this up carefully: doti texts too often, or at the wrong moments. Show me exactly what will be remembered, who or what can reference it, and how I erase it, before we rely on it. Review together on Thursday 02 September evening."

**Run.** For doti texts too often, or at the wrong moments, Doti works the skill in order: (1) State your quiet hours and what counts as urgent enough to break them; (2) Batch non-urgent results into one daily digest text at a fixed time; (3) Ask for one-line status texts for long tasks instead of progress narration; (4) Test for three days, then adjust; note that enforcement is by instruction, NOT VERIFIED as a hard setting. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a readable memory entry (or character/world definition) you can edit or erase, with its sharing setting visible, tied to this job (doti texts too often, or at the wrong moments), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Do not assume a do-not-disturb integration exists; it was not documented. Instruction plus review is the control — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Something told in one context (a character chat, a private thread) is referenced in another where it does not belong.** Recovery: Assume memory is shared across characters/threads unless documented otherwise; erase anything you would not want resurfaced.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in quiet reporting rules (doti), that means 'doti texts too often, or at the wrong moments' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Test erasure on a low-stakes entry and confirm it no longer resurfaces.
- [ ] Confirm sharing settings on anything published, after the last edit, not before it.
- [ ] Evidence for quiet reporting rules (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: State your quiet hours and what counts as urgent enough to break them.
- [ ] The approval gate held: nothing in quiet reporting rules (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Characters are AI versions, not real people; character/roleplay features are adults-only where documented and never a substitute for human support.
- Other people's private details are not stored as memory facts about them without a need and a basis.
- Never tell the agent anything you would not want referenced in a group or character chat unless erasure is verified.
- Doti-specific, applied to quiet reporting rules (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.

## Capability grounding

For quiet reporting rules (doti) (doti texts too often, or at the wrong moments), this skill rests on documented Doti capability: scheduled routines (for example a 7 AM weekday headline roundup) and persistent memory of preferences, people and projects until deleted or expired (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
