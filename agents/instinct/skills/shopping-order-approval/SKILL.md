---
name: shopping-order-approval
description: "Instinct skill: Shopping order approval. An order through a connected shopping application needs a final check."
---

# Instinct skill: Shopping order approval

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

An order through a connected shopping application needs a final check.

## Inputs to gather first

- Item and variant
- Seller
- Quantity
- Delivery address and date need
- Price ceiling

## Workflow

1. Require item, variant, seller, total with delivery and fees, and return terms in one approval request
2. Check the delivery date against your need
3. Approve the exact total
4. Keep the order confirmation outside the chat

## Approval gate

Which shopping applications are supported is NOT VERIFIED; confirm coverage before planning around it.

## Evidence of done

Order placed as approved, with confirmation and return window recorded

## Instinct-specific notes

Shopping-application connection and payment through Link or a credit card are documented for Instinct; which shops are supported is NOT VERIFIED. Require item, variant, seller, delivery estimate, total including fees, and return terms before approving, because a correct product from the wrong seller is still a failed errand.
## Worked example

Take a concrete case — an order that must arrive by a fixed date, with a firm total budget including delivery, two acceptable substitutes and one brand that is explicitly not acceptable.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Item and variant.
- Seller.
- Quantity.
- Delivery address and date need.
- Price ceiling.

The ask, stated plainly: "An order through a connected shopping application needs a final check." — with a ceiling of £180 where money is involved, a decision needed within 48 hours, and Monday as the hard deadline.

Instinct works the reversible steps first — in this skill that includes: approve the exact total. It reports options and evidence before any committing step, not after.

Approval moment: Which shopping applications are supported is NOT VERIFIED; confirm coverage before planning around it. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Order placed as approved, with confirmation and return window recorded. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Substitution or upsell breaks the brief.** The basket quietly gains a pricier variant, warranty or membership. Recovery: compare the final basket line by line against the brief before paying, remove additions, and require basket read-back on the approval step.
- **Delivery promise missed.** The quoted date was marketing copy, not a committed slot. Recovery: get the committed date/window in the order confirmation, plan the fallback while cancellation is still free, and record the merchant's remedy terms.
- **Wrong item, painful return.** Size, model or specification differs from what was needed. Recovery: check the exact SKU/spec on the confirmation before dispatch where possible, and keep packaging/receipts until the return window closes.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: order placed as approved, with confirmation and return window recorded.
- [ ] Approval gate respected: which shopping applications are supported is NOT VERIFIED; confirm coverage before planning around it. Confirm the approval you gave matches what was actually executed.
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

This skill rests on documented Instinct capabilities in [capabilities](../../capabilities.md): "Sort out and pay bills after your approval". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: general availability is NOT VERIFIED (access has been invite/waitlist controlled).

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
