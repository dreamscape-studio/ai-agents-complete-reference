---
name: ollie-top-up-pricing-skill
description: Top-up pricing discipline with Ollie. Use when the deliverable is per-message top-ups at $0.30 or $0.25 historically and the approval gate must stay human.
---

# Top-up pricing discipline (Ollie)

[Ollie overview](../../README.md) | [All Ollie skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Ollie or its maker. Ollie shut down effective 2026-11-06; this page is historical/migration reference only. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Ollie shut down on 2026-11-06, so use this only to preserve, rebuild or replace the historical capability; never send work to the closed service. Use as a repeatable operating skill whenever top-up pricing lands on you and the deliverable is per-message top-ups at $0.30 or $0.25 historically.

Grounding: Ollie is a historical, text-only family assistant shut down effective 2026-11-06: it read connected email/calendar information, sent shared family briefings and deadline alerts, and helped with schedules, reminders, meals and groceries, with a separate Ollie for Meals app; everything in this expansion is migration and historical reference, never a current offer. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: historical Everyday/Always-On tiers
- Deliverable: per-message top-ups at $0.30 or $0.25 historically
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: replacement overage pricing written into the budget

## Steps

1. State the outcome in one sentence: per-message top-ups at $0.30 or $0.25 historically, from historical Everyday/Always-On tiers, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify replacement overage pricing written into the budget.
4. Approve the exact action only; treat top-up spend invisible until the statement as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes before reconnecting any account, paying any successor, or sharing exported family data with a replacement. For top-up pricing specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is top-up spend invisible until the statement. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Replacement overage pricing written into the budget.
- The deliverable itself (per-message top-ups at $0.30 or $0.25 historically) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Post-shutdown data-deletion timing and export format beyond the promised text export are NOT VERIFIED.
- The service is closed; it cannot be adopted, reconnected or relied on as a current product.
- Fitness/wearable and broader app integrations were roadmap items, not available; treating them as historical features is NOT VERIFIED
- Pricing context: No current price: Ollie shut down on 2026-11-06, billing was to be cancelled with refunds for partial/unused months; historical tiers were Free $0 (50 messages/month plus 6/day), Everyday $25/month (150/month plus 10/day, one subscription per family group, top-ups $0.30/message) and Always-On $100/month (1,000/month plus 15/day, top-ups $0.25/message), one message counting as one Ollie reply and daily allowances not accumulating. Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: a EUR 42 charge from a vendor you half-recognise, due Wednesday, with the receipt sitting in email. The job is per-message top-ups at $0.30 or $0.25 historically. Run it by hand or with a replacement you have chosen, using the historical Ollie workflow as the specification — Ollie itself shut down on 2026-11-06 and cannot execute any step.

Inputs handed over:
- Source: historical Everyday/Always-On tiers, opened and checked before the request is sent
- Plus, stated up front: the exact amount, currency, due date and the account it would leave.

Request: "Rebuild this without Ollie: per-message top-ups at $0.30 or $0.25 historically. Show me the plan first and flag anything you cannot confirm as NOT VERIFIED."

Output that counts: Replacement overage pricing written into the budget, produced for the Wednesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — top-up spend invisible until the statement.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The amount in the summary is rounded or in the wrong currency, so approval is given for a different sum than the one charged.** Recovery: stop before approving, demand the unrounded figure with currency and fees itemised, and re-approve only the corrected total.
- **A recurring charge is treated as one-off, so cancelling or approving once silently repeats next cycle.** Recovery: ask explicitly whether it renews, on what date, and record the renewal date in your own calendar before deciding.
- **The agent reports success from its own summary while the provider still shows the charge pending or failed.** Recovery: check the provider or bank view directly; treat the task as open until the provider-side status matches.

## Verification checklist

- [ ] The evidence this skill promises actually exists: replacement overage pricing written into the budget.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify replacement overage pricing written into the budget".
- [ ] The amount, currency and recipient match the source document digit for digit.
- [ ] Whether the charge recurs, and its next date, is stated explicitly.
- [ ] The provider-side record (bank, store or billing page) shows the same status the agent reported.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Never approve a payment whose total, currency and recipient are not all shown in the same prompt.
- Set a hard ceiling for this skill in advance; anything above it is decided by you outside the chat, not negotiated inside it.
- Card numbers, bank logins and one-time codes never enter the conversation, even if the agent asks to 'just confirm' them.
- Ollie-specific boundary: Ollie is closed — it shut down effective 2026-11-06 — so this skill is historical/migration reference only and must never be run as a live Ollie procedure or depend on the old text thread answering. Post-shutdown data-deletion timing and export format beyond the promised text export are NOT VERIFIED; treat any surviving family data as sensitive and keep it under household control (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

No capability row in [Ollie capabilities](../../capabilities.md) names this exact job, so treat the agent's ability to do it end-to-end as NOT VERIFIED and confirm it in official sources before relying on it. The safety rules above follow [Ollie safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ollie sources.
## Related

- [Ollie overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)
