---
name: doti-purchase-approval-gate
description: "Purchase Approval Gate with Doti, the texting AI assistant. Use when: Doti can assist with purchases; you want a hard ceiling."
---

# Purchase Approval Gate (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
Doti can assist with purchases; you want a hard ceiling.

## Steps
1. Write your standing rule: alert only, or buy under a stated amount with confirmation.
2. Require item, seller, total with tax/shipping, and return terms in the approval text.
3. Approve by naming the item and total, not a bare yes.
4. Log purchases Doti made; review monthly against statements.

## Guardrail
Vault payment details make buying easy. Ease is exactly why the gate exists.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.

## Worked example

**Input.** You message Doti: "Set this up as a persistent task: doti can assist with purchases; you want a hard ceiling. One-sentence outcome, deadline Thursday 28 January at 09:00, explicit ceiling, and it pauses at needs-review before anything consequential. Show me the brief back before starting."

**Run.** For doti can assist with purchases; you want a hard ceiling, Doti works the skill in order: (1) Write your standing rule: alert only, or buy under a stated amount with confirmation; (2) Require item, seller, total with tax/shipping, and return terms in the approval text; (3) Approve by naming the item and total, not a bare yes; (4) Log purchases Doti made; review monthly against statements. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the task record itself: outcome, state (in-progress/needs-review/done), ceiling, deadline with timezone, and the evidence attached at close, tied to this job (doti can assist with purchases; you want a hard ceiling), plus a plain statement of anything still open. That matches this skill's evidence bar: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page). A report alone is not proof.

## Failure modes and recovery

- **Vault payment details make buying easy. Ease is exactly why the gate exists — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A checkpoint summary omits the one decision that was still open, so work resumes on a false premise.** Recovery: Checkpoints list open decisions explicitly, even when the list is 'none'.
- **The headline price fits the ceiling but fees, taxes, or a renewal term push the real total over it.** Recovery: Require the all-in total before any yes, and re-check the renewal/cancellation terms on the source page, not the summary.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in purchase approval gate (doti), that means 'doti can assist with purchases; you want a hard ceiling' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Open the task record and match state, ceiling, and deadline against the brief you approved.
- [ ] Check the attached evidence at its source (link, diff, receipt), not the task's own summary of itself.
- [ ] Evidence for purchase approval gate (doti) is present and checked at the source: Keep the task text, Doti's completion report, and your verification of the actual artifact (sent item, booking, source page).
- [ ] The opening step actually happened, not just the reminder: Write your standing rule: alert only, or buy under a stated amount with confirmation.
- [ ] The approval gate held: nothing in purchase approval gate (doti) was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Cost per task type is reported during the first two weeks; vague metering is where surprise bills come from.
- Delegation does not delegate accountability: the approval gate for send/book/buy/widen stays with you however the task is routed.
- A standing rule created by one task is reviewed before it governs the next ten.
- Doti-specific, applied to purchase approval gate (doti): Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Never paste full card numbers, one-time codes, or bank logins into chat; use official connect flows only, preferring read-only access.

## Capability grounding

For purchase approval gate (doti) (doti can assist with purchases; you want a hard ceiling), this skill rests on documented Doti capability: opening real websites, checking pages and filling forms; terms also describe help with bookings, reservations, purchases and transmitting documents by fax at your direction, plus website watching (for example checking an appointment site every morning) (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.
