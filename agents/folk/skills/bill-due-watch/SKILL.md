---
name: bill-due-watch
description: "Bill Due Watch skill."
---

# Bill due watch skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Reminders before bills and renewals are due.

## Folk-specific setup

Enter bill names, due days, typical amounts, and alert lead time; never share full account numbers.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Pay through official channels only; Folk reminders do not pay bills.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Watch this for me: reminders before bills and renewals are due. Ceiling is $25 total including fees; if the real total is above that, stop and show me the breakdown instead of proceeding. Report by Saturday 27 March, before 19:00."

**Run.** For reminders before bills and renewals are due, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an itemised total of $25 with fees shown separately, plus the source link or receipt, tied to this job (reminders before bills and renewals are due), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Pay through official channels only; Folk reminders do not pay bills — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A recurring charge renews during the watch window because the reminder arrived after the billing date.** Recovery: Set the alert at least one billing cycle early and record the cancel-by date, not just the charge date.
- **Fine print (renewal, eligibility, exclusions) contradicts the headline claim and is only found after committing.** Recovery: Read the terms section that governs money and cancellation before any yes; quote the clause, not a paraphrase.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in bill due watch, that means 'reminders before bills and renewals are due' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm the amount, currency, and billing date match the artifact, not just the agent's summary.
- [ ] Confirm the cancel/renewal date is recorded where you will see it before it passes.
- [ ] Evidence for bill due watch is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for bill due watch were confirmed before starting, in particular: Enter bill names, due days, typical amounts, and alert lead time; never share full account numbers.
- [ ] The approval gate held: nothing in bill due watch was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Read-only money visibility (balances/transactions) must never be widened to moving money without a separate, deliberate decision.
- Refund and chargeback routes are recorded before paying, while they are still easy to find.
- A ceiling is a hard stop, not a target: totals above it need a fresh explicit yes with the itemised breakdown visible.
- Folk-specific, applied to bill due watch: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Personal details are not submitted to 'check eligibility' during research; that is a consequential action, not a lookup.

## Capability grounding

For bill due watch (reminders before bills and renewals are due), this skill rests on documented Folk capability: flight and price tracking, restaurant booking, meeting notes, email drafting with approval before sending, subscription and money watching, group-plan coordination, and code changes with pull requests, as reported earlier in 2026 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). That capability was reported earlier in 2026 and is NOT VERIFIED for a new Folk account today; test 'reminders before bills and renewals are due' with a low-stakes run before relying on it.
