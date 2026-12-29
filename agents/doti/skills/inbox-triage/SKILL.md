---
name: doti-inbox-triage
description: "Inbox Triage with Doti, the texting AI assistant. Use when: Gmail is connected and you want urgent mail surfaced by text."
---

# Inbox Triage (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Gmail is connected and you want urgent mail surfaced by text.

## Steps
1. Ask for urgent items only, one line each, with sender and deadline.
2. Define urgent for you: named people, money, deadlines within 48 hours.
3. Ask Doti to draft replies in drafts, never send during triage.
4. Review the drafts; send the good ones yourself until trust is earned.

## Guardrail
Triage reads message bodies. Connect Gmail only if that exposure is acceptable.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Work this inbox/thread for me: gmail is connected and you want urgent mail surfaced by text. Drafts only — nothing sends in my name. Flag anything urgent separately and show me the exact wording you propose for each reply by the evening before 22 January."

**Run.** For gmail is connected and you want urgent mail surfaced by text, Doti works the skill in order: (1) Ask for urgent items only, one line each, with sender and deadline; (2) Define urgent for you: named people, money, deadlines within 48 hours; (3) Ask Doti to draft replies in drafts, never send during triage; (4) Review the drafts; send the good ones yourself until trust is earned. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a decision list of drafts, each with recipient, exact proposed wording, and the source message it answers, tied to this job (gmail is connected and you want urgent mail surfaced by text), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Triage reads message bodies. Connect Gmail only if that exposure is acceptable — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A draft answers an older message in the thread, not the latest one.** Recovery: Quote the exact message being answered in the decision list and re-check thread state before sending.
- **The brief names activities instead of an outcome, so the task can be 'busy' forever without ever being done.** Recovery: Rewrite the brief as outcome plus evidence of done; if evidence cannot be named, the task is not ready to delegate.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in inbox triage (doti), that means 'gmail is connected and you want urgent mail surfaced by text' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Compare each approved draft with what actually sits in sent items, word for word.
- [ ] Spot-check the highest-stakes thread against the original message, not the triage summary.
- [ ] Evidence for inbox triage (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Ask for urgent items only, one line each, with sender and deadline.
- [ ] The approval gate held: nothing in inbox triage (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Group threads are treated as public to the group; nothing private is drafted into them.
- Sending in your name always waits for your yes on the exact recipient and wording, however routine it feels.
- Private threads stay private: content from one conversation is never quoted into another without your say-so.
- Doti-specific, applied to inbox triage (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- A task brief never contains secrets; credentials live in the platform's vault/connect flow, referenced, not pasted.

## Capability grounding

For inbox triage (doti) (gmail is connected and you want urgent mail surfaced by text), this skill rests on documented Doti capability: inbox triage that flags urgent mail and drafts replies in your drafts folder for review (Google account required) (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
