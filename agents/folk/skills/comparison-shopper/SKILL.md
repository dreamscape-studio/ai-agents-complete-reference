---
name: comparison-shopper
description: "Comparison Shopper skill."
---

# Comparison shopper skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Compare named products on criteria you choose.

## Folk-specific setup

List candidates or criteria, must-haves, budget, and table format; ask for total cost including fees/shipping.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Prices and stock change; verify at the merchant.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Watch this for me: compare named products on criteria you choose. Ceiling is £60 total including fees; if the real total is above that, stop and show me the breakdown instead of proceeding. Report by the evening before 06 February."

**Run.** For compare named products on criteria you choose, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an itemised total of £60 with fees shown separately, plus the source link or receipt, tied to this job (compare named products on criteria you choose), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Prices and stock change; verify at the merchant — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A 'free' tier quietly converts to paid because the trial end was never recorded.** Recovery: Record trial end and cancel-by dates at sign-up; alert before conversion, not after the charge.
- **A confident summary rests on a stale page, a sponsored listing, or a review of a different model/variant.** Recovery: Require source links with dates, separate sponsored from organic results, and re-check the decisive spec on the maker's page.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in comparison shopper, that means 'compare named products on criteria you choose' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Recompute the total yourself from the source page or receipt, including fees and renewal terms.
- [ ] Confirm the amount, currency, and billing date match the artifact, not just the agent's summary.
- [ ] Evidence for comparison shopper is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for comparison shopper were confirmed before starting, in particular: List candidates or criteria, must-haves, budget, and table format; ask for total cost including fees/shipping.
- [ ] The approval gate held: nothing in comparison shopper was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Set one monthly ceiling that counts plan price, credits/top-ups, and purchases together, not three separate budgets.
- Never paste full card numbers, one-time codes, or bank logins into chat; use official connect flows only, preferring read-only access.
- Read-only money visibility (balances/transactions) must never be widened to moving money without a separate, deliberate decision.
- Folk-specific, applied to comparison shopper: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Research is read-only: no purchase, booking, application, or sign-up follows from a shortlist without your separate yes.

## Capability grounding

For comparison shopper (compare named products on criteria you choose), this skill rests on documented Folk capability: flight and price tracking, restaurant booking, meeting notes, email drafting with approval before sending, subscription and money watching, group-plan coordination, and code changes with pull requests, as reported earlier in 2026 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). That capability was reported earlier in 2026 and is NOT VERIFIED for a new Folk account today; test 'compare named products on criteria you choose' with a low-stakes run before relying on it.
