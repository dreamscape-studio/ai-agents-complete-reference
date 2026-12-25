---
name: memory-audit
description: "Memory Audit skill."
---

# Memory audit skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Scheduled review of what Folk remembers, with corrections.

## Folk-specific setup

Ask monthly by topic; correct or erase entries; confirm fixed versions in thread.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Shared character memory means audits protect every chat, not just tasks.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Set this up carefully: scheduled review of what Folk remembers, with corrections. Show me exactly what will be remembered, who or what can reference it, and how I erase it, before we rely on it. Review together on Wednesday 03 March at 10:30."

**Run.** For scheduled review of what Folk remembers, with corrections, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a readable memory entry (or character/world definition) you can edit or erase, with its sharing setting visible, tied to this job (scheduled review of what Folk remembers, with corrections), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Shared character memory means audits protect every chat, not just tasks — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Something told in one context (a character chat, a private thread) is referenced in another where it does not belong.** Recovery: Assume memory is shared across characters/threads unless documented otherwise; erase anything you would not want resurfaced.
- **Parallel or queued tasks collide on the same file, account, or recipient and overwrite each other's state.** Recovery: Give each task exclusive scope (paths, accounts, recipients) and a single integration point that merges results in order.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in memory audit, that means 'scheduled review of what Folk remembers, with corrections' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Test erasure on a low-stakes entry and confirm it no longer resurfaces.
- [ ] Confirm sharing settings on anything published, after the last edit, not before it.
- [ ] Evidence for memory audit is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for memory audit were confirmed before starting, in particular: Ask monthly by topic; correct or erase entries; confirm fixed versions in thread.
- [ ] The approval gate held: nothing in memory audit was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Other people's private details are not stored as memory facts about them without a need and a basis.
- Never tell the agent anything you would not want referenced in a group or character chat unless erasure is verified.
- Passwords, codes, IDs, and other people's private details do not belong in memory, stories, or shared items.
- Folk-specific, applied to memory audit: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Delegation does not delegate accountability: the approval gate for send/book/buy/widen stays with you however the task is routed.

## Capability grounding

For memory audit (scheduled review of what Folk remembers, with corrections), this skill rests on documented Folk capability: one memory shared by every character that you can read, edit and erase, or tell a character to forget specific items; calls are remembered like texts (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
