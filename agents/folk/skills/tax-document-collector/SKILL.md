---
name: tax-document-collector
description: "Tax Document Collector skill."
---

# Tax document collector skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Checklist and reminders for gathering tax documents.

## Folk-specific setup

List document types and deadlines for your jurisdiction; store checkmarks, not document images, in chat.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Tax rules are jurisdiction-specific; use qualified advice.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Watch this for me: checklist and reminders for gathering tax documents. Ceiling is €90 total including fees; if the real total is above that, stop and show me the breakdown instead of proceeding. Report by the evening before 27 February."

**Run.** For checklist and reminders for gathering tax documents, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an itemised total of €90 with fees shown separately, plus the source link or receipt, tied to this job (checklist and reminders for gathering tax documents), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Tax rules are jurisdiction-specific; use qualified advice — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Credits or usage burn faster than the plan assumed and the month ends mid-task.** Recovery: Track burn weekly against the ceiling and set a hard stop or top-up decision point in advance.
- **The output is built from an outdated copy, so correct-looking work answers the wrong version.** Recovery: Name the source file and its modified date in the brief; verify version before work starts and again before delivery.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in tax document collector, that means 'checklist and reminders for gathering tax documents' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Recompute the total yourself from the source page or receipt, including fees and renewal terms.
- [ ] Confirm the amount, currency, and billing date match the artifact, not just the agent's summary.
- [ ] Evidence for tax document collector is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for tax document collector were confirmed before starting, in particular: List document types and deadlines for your jurisdiction; store checkmarks, not document images, in chat.
- [ ] The approval gate held: nothing in tax document collector was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Refund and chargeback routes are recorded before paying, while they are still easy to find.
- A ceiling is a hard stop, not a target: totals above it need a fresh explicit yes with the itemised breakdown visible.
- Set one monthly ceiling that counts plan price, credits/top-ups, and purchases together, not three separate budgets.
- Folk-specific, applied to tax document collector: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Originals are never overwritten by an agent draft; work on copies and keep your own export of anything important.

## Capability grounding

For tax document collector (checklist and reminders for gathering tax documents), this skill rests on documented Folk capability: practical help and agent actions under the terms (browse, use tools, connect authorised services, schedule, remember), with optional Plaid bank link described as read-only balances/transactions that cannot move money, and a Google read-only option where Folk can see but never send, edit or delete (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.
