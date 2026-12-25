---
name: deal-radar
description: "Deal Radar skill."
---

# Deal radar skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Follow brands/stores and receive only worthwhile drops, restocks, or codes.

## Folk-specific setup

List brands, categories, minimum discount, and max alerts per week; separate watching from buying.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Promo codes expire and can be fake; verify at checkout.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Watch this for me: follow brands/stores and receive only worthwhile drops, restocks, or codes. Ceiling is $40 total including fees; if the real total is above that, stop and show me the breakdown instead of proceeding. Report by the evening before 07 October."

**Run.** For follow brands/stores and receive only worthwhile drops, restocks, or codes, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an itemised total of $40 with fees shown separately, plus the source link or receipt, tied to this job (follow brands/stores and receive only worthwhile drops, restocks, or codes), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Promo codes expire and can be fake; verify at checkout — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A price drop or bill alert fires on a stale or wrong-variant listing, so the 'saving' is not buyable.** Recovery: Open the source, confirm variant, stock, and total at checkout level before acting; log false alerts with dates and tighten the match rule.
- **A confident summary rests on a stale page, a sponsored listing, or a review of a different model/variant.** Recovery: Require source links with dates, separate sponsored from organic results, and re-check the decisive spec on the maker's page.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in deal radar, that means 'follow brands/stores and receive only worthwhile drops, restocks, or codes' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Recompute the total yourself from the source page or receipt, including fees and renewal terms.
- [ ] Confirm the amount, currency, and billing date match the artifact, not just the agent's summary.
- [ ] Evidence for deal radar is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for deal radar were confirmed before starting, in particular: List brands, categories, minimum discount, and max alerts per week; separate watching from buying.
- [ ] The approval gate held: nothing in deal radar was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- A ceiling is a hard stop, not a target: totals above it need a fresh explicit yes with the itemised breakdown visible.
- Set one monthly ceiling that counts plan price, credits/top-ups, and purchases together, not three separate budgets.
- Never paste full card numbers, one-time codes, or bank logins into chat; use official connect flows only, preferring read-only access.
- Folk-specific, applied to deal radar: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Research is read-only: no purchase, booking, application, or sign-up follows from a shortlist without your separate yes.

## Capability grounding

For deal radar (follow brands/stores and receive only worthwhile drops, restocks, or codes), this skill rests on documented Folk capability: flight and price tracking, restaurant booking, meeting notes, email drafting with approval before sending, subscription and money watching, group-plan coordination, and code changes with pull requests, as reported earlier in 2026 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). That capability was reported earlier in 2026 and is NOT VERIFIED for a new Folk account today; test 'follow brands/stores and receive only worthwhile drops, restocks, or codes' with a low-stakes run before relying on it.
