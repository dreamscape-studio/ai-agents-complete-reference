---
name: hark-pro-parallel-browser-price-sweep
description: Use Hark's documented multi-browser Handoff to compare the same item across merchants in one pass instead of serial tabs.
---

# Parallel Browser Price Sweep (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Use Hark's documented multi-browser Handoff to compare the same item across merchants in one pass instead of serial tabs.

## Hark surface
Handoff (up to six simultaneous browsers per Hark launch material). Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Freeze the exact specification first: model, size, condition, warranty, delivery postcode
2. Assign one merchant per browser and record delivered price, not headline price
3. Flag listings that differ in specification instead of silently averaging them

## Approval gate
Any purchase; also creating merchant accounts to unlock a price. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
A table of merchant, delivered total, delivery date, return terms and source link per row. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Comparing a marketplace third-party seller with a first-party listing as if return rights were equal. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: an order that must arrive by a fixed date, with a firm total budget including delivery, two acceptable substitutes and one brand that is explicitly not acceptable.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

You state the outcome in one sentence — "Use Hark's documented multi-browser Handoff to compare the same item across merchants in one pass instead of serial tabs." — plus the bounds: $60 ceiling where spend applies, decision inside ten days, nothing committed after Monday without a fresh yes.

Hark Pro works the reversible steps first — in this skill that includes: assign one merchant per browser and record delivered price, not headline price. It reports options and evidence before any committing step, not after.

Approval moment: Any purchase; also creating merchant accounts to unlock a price. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: A table of merchant, delivered total, delivery date, return terms and source link per row. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Comparing a marketplace third-party seller with a first-party listing as if return rights were equal. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Wrong item, painful return.** Size, model or specification differs from what was needed. Recovery: check the exact SKU/spec on the confirmation before dispatch where possible, and keep packaging/receipts until the return window closes.
- **Substitution or upsell breaks the brief.** The basket quietly gains a pricier variant, warranty or membership. Recovery: compare the final basket line by line against the brief before paying, remove additions, and require basket read-back on the approval step.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: A table of merchant, delivered total, delivery date, return terms and source link per row.
- [ ] Approval gate respected: any purchase; also creating merchant accounts to unlock a price. Confirm the approval you gave matches what was actually executed.
- [ ] Order confirmation matches the approved items, quantities, total and delivery window.
- [ ] Return/refund terms and deadlines are recorded with the order reference.
- [ ] The charge on the statement equals the confirmed total.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Age-restricted, regulated or high-value goods follow the merchant's verification rules; the agent never works around them.
- The approval shows the full basket, delivery fees and total; no stored card is charged on a vague 'order it'.
- Delivery address and recipient details are shared only with the merchant fulfilling the order.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

This skill rests on documented Hark Pro capabilities in [capabilities](../../capabilities.md): "Handoff cloud computer with a full browser". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: usage limits are described only as multiples, not concrete quotas, so exact headroom for a long run is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
