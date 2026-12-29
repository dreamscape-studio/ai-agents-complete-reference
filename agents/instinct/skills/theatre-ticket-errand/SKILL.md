---
name: instinct-theatre-ticket-errand
description: "Theatre ticket errand with Instinct: booking theatre tickets with seat, access and exchange rules."
---

# Theatre ticket errand — Instinct skill

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../../capabilities.md), [pricing and limits](../../pricing-and-limits.md) and [sources](../../sources.md).

## When to use

Use this when booking theatre tickets with seat, access and exchange rules. It is grounded in Instinct's documented surfaces: conversational errands by text and phone, restaurant and travel handling, rescheduling, bill sorting and payment after approval, and connected email, calendar, documents and shopping apps. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for booking theatre tickets with seat, access and exchange rules in one sentence, with deadline and timezone
- Source records or links Instinct should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the ticket confirmation with seat details will be filed outside Instinct

## Steps

1. Prepare the inputs below and state the goal for booking theatre tickets with seat, access and exchange rules in one sentence with its deadline and ceiling.
2. Let Instinct do the reversible research and drafting steps, reporting gaps instead of guessing over them.
3. Check the draft or shortlist against the source before any committing step is attempted.
4. Pass the approval gate below explicitly; silence or a vague summary is never approval.
5. Verify the ticket confirmation with seat details in the source system, log cost and outcome, and feed corrections back into standing rules.

## Approval gate

Stop and get an explicit yes before buying resale tickets above face value. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the ticket confirmation with seat details exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.
- Whether Instinct supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is buying resale tickets above face value; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.
## Worked example

Take a concrete case — an order that must arrive by a fixed date, with a firm total budget including delivery, two acceptable substitutes and one brand that is explicitly not acceptable.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- The goal for booking theatre tickets with seat, access and exchange rules in one sentence, with deadline and timezone.
- Source records or links Instinct should work from, and what it must not use.
- Budget, volume or time ceiling, and how it counts toward your monthly limit.
- The must-not list: people, merchants, data or terms that are out of bounds.
- Where the ticket confirmation with seat details will be filed outside Instinct.

The instruction names the outcome ("Use this when booking theatre tickets with seat, access and exchange rules."), the ceiling ($90 where money applies), the decision point (within 48 hours) and the deadline (Thursday).

Instinct works the reversible steps first — in this skill that includes: check the draft or shortlist against the source before any committing step is attempted. It reports options and evidence before any committing step, not after.

Approval moment: Stop and get an explicit yes before buying resale tickets above face value. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: the ticket confirmation with seat details exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Delivery promise missed.** The quoted date was marketing copy, not a committed slot. Recovery: get the committed date/window in the order confirmation, plan the fallback while cancellation is still free, and record the merchant's remedy terms.
- **Wrong item, painful return.** Size, model or specification differs from what was needed. Recovery: check the exact SKU/spec on the confirmation before dispatch where possible, and keep packaging/receipts until the return window closes.
- **Substitution or upsell breaks the brief.** The basket quietly gains a pricier variant, warranty or membership. Recovery: compare the final basket line by line against the brief before paying, remove additions, and require basket read-back on the approval step.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: the ticket confirmation with seat details exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone.
- [ ] Approval gate respected: stop and get an explicit yes before buying resale tickets above face value. Confirm the approval you gave matches what was actually executed.
- [ ] Return/refund terms and deadlines are recorded with the order reference.
- [ ] The charge on the statement equals the confirmed total.
- [ ] Order confirmation matches the approved items, quantities, total and delivery window.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Delivery address and recipient details are shared only with the merchant fulfilling the order.
- Age-restricted, regulated or high-value goods follow the merchant's verification rules; the agent never works around them.
- The approval shows the full basket, delivery fees and total; no stored card is charged on a vague 'order it'.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

No single documented capability in [capabilities](../../capabilities.md) maps cleanly onto this exact skill, so treat the fit as NOT VERIFIED: confirm the surface exists on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: future pricing is unpublished, so the long-run cost of this delegation is NOT VERIFIED.

Skill-specific limit already recorded above: General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.

## Related

- [All Instinct skills](../README.md)
- [Instinct overview](../../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
