---
name: hark-pro-ticket-buying-with-seat-rules
description: Buy event tickets through Handoff only inside pre-set seat, price and resale rules.
---

# Ticket Buying With Seat Rules (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Buy event tickets through Handoff only inside pre-set seat, price and resale rules.

## Hark surface
Handoff ordering. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Define sections, max per-ticket price including fees, and whether resale is allowed
2. Require the seat map position in the approval request
3. Official primary seller first unless resale is explicitly approved

## Approval gate
Payment, and any resale purchase. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Order confirmation with section/row/seat and total fees. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Fees revealed at the last step pushing the total past the ceiling unnoticed. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Take a concrete case — an order that must arrive by a fixed date, with a firm total budget including delivery, two acceptable substitutes and one brand that is explicitly not acceptable.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

The ask, stated plainly: "Buy event tickets through Handoff only inside pre-set seat, price and resale rules." — with a ceiling of £250 where money is involved, a decision needed within 48 hours, and Thursday as the hard deadline.

Hark Pro works the reversible steps first — in this skill that includes: require the seat map position in the approval request. It reports options and evidence before any committing step, not after.

Approval moment: Payment, and any resale purchase. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Order confirmation with section/row/seat and total fees. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Fees revealed at the last step pushing the total past the ceiling unnoticed. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Delivery promise missed.** The quoted date was marketing copy, not a committed slot. Recovery: get the committed date/window in the order confirmation, plan the fallback while cancellation is still free, and record the merchant's remedy terms.
- **Wrong item, painful return.** Size, model or specification differs from what was needed. Recovery: check the exact SKU/spec on the confirmation before dispatch where possible, and keep packaging/receipts until the return window closes.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: order confirmation with section/row/seat and total fees.
- [ ] Approval gate respected: payment, and any resale purchase. Confirm the approval you gave matches what was actually executed.
- [ ] Order confirmation matches the approved items, quantities, total and delivery window.
- [ ] Return/refund terms and deadlines are recorded with the order reference.
- [ ] The charge on the statement equals the confirmed total.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Delivery address and recipient details are shared only with the merchant fulfilling the order.
- Age-restricted, regulated or high-value goods follow the merchant's verification rules; the agent never works around them.
- The approval shows the full basket, delivery fees and total; no stored card is charged on a vague 'order it'.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Handoff ordering. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: the country availability list is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
