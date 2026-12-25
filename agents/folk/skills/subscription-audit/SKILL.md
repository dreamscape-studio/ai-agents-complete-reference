---
name: subscription-audit
description: "Subscription Audit skill."
---

# Subscription audit skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Surface recurring charges and forgotten subscriptions for review.

## Folk-specific setup

Use read-only bank link only if you choose it, or paste a redacted statement summary; ask for renewal dates and cancellation paths.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Bank access is sensitive; read-only cannot move money, and cancellation still needs your action.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Watch this for me: surface recurring charges and forgotten subscriptions for review. Ceiling is $75 total including fees; if the real total is above that, stop and show me the breakdown instead of proceeding. Report by Friday 29 January evening."

**Run.** For surface recurring charges and forgotten subscriptions for review, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an itemised total of $75 with fees shown separately, plus the source link or receipt, tied to this job (surface recurring charges and forgotten subscriptions for review), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Bank access is sensitive; read-only cannot move money, and cancellation still needs your action — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **The headline price fits the ceiling but fees, taxes, or a renewal term push the real total over it.** Recovery: Require the all-in total before any yes, and re-check the renewal/cancellation terms on the source page, not the summary.
- **Parallel or queued tasks collide on the same file, account, or recipient and overwrite each other's state.** Recovery: Give each task exclusive scope (paths, accounts, recipients) and a single integration point that merges results in order.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in subscription audit, that means 'surface recurring charges and forgotten subscriptions for review' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm the amount, currency, and billing date match the artifact, not just the agent's summary.
- [ ] Confirm the cancel/renewal date is recorded where you will see it before it passes.
- [ ] Evidence for subscription audit is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for subscription audit were confirmed before starting, in particular: Use read-only bank link only if you choose it, or paste a redacted statement summary; ask for renewal dates and cancellation paths.
- [ ] The approval gate held: nothing in subscription audit was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Never paste full card numbers, one-time codes, or bank logins into chat; use official connect flows only, preferring read-only access.
- Read-only money visibility (balances/transactions) must never be widened to moving money without a separate, deliberate decision.
- Refund and chargeback routes are recorded before paying, while they are still easy to find.
- Folk-specific, applied to subscription audit: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Delegation does not delegate accountability: the approval gate for send/book/buy/widen stays with you however the task is routed.

## Capability grounding

For subscription audit (surface recurring charges and forgotten subscriptions for review), this skill rests on documented Folk capability: one memory shared by every character that you can read, edit and erase, or tell a character to forget specific items; calls are remembered like texts (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
