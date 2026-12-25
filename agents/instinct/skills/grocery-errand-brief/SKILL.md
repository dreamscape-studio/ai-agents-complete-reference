---
name: grocery-errand-brief
description: "Instinct skill: Grocery errand brief. A grocery order where substitutions make or break it. Grocery-specific coverage is NOT VERIFIED."
---

# Instinct skill: Grocery errand brief

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A grocery order where substitutions make or break it. Grocery-specific coverage is NOT VERIFIED.

## Inputs to gather first

- List with quantities
- Substitution rules per item
- Delivery window
- Budget

## Workflow

1. Mark each item: exact only, substitute freely, or skip if unavailable
2. Set the delivery window you can actually receive
3. Approve the basket total before checkout
4. Check the delivered order against the list and report gaps

## Approval gate

Substitution rules are the brief; without them the agent optimises for availability, not your dinner.

## Evidence of done

Delivered order matching the list, substitutions within your rules

## Instinct-specific notes

Shopping-application connection and payment through Link or a credit card are documented for Instinct; which shops are supported is NOT VERIFIED. Require item, variant, seller, delivery estimate, total including fees, and return terms before approving, because a correct product from the wrong seller is still a failed errand.
## Worked example

Take a concrete case — an order that must arrive by a fixed date, with a firm total budget including delivery, two acceptable substitutes and one brand that is explicitly not acceptable.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- List with quantities.
- Substitution rules per item.
- Delivery window.
- Budget.

The instruction names the outcome ("A grocery order where substitutions make or break it."), the ceiling ($150 where money applies), the decision point (inside ten days) and the deadline (Monday).

Instinct works the reversible steps first — in this skill that includes: approve the basket total before checkout. It reports options and evidence before any committing step, not after.

Approval moment: Substitution rules are the brief; without them the agent optimises for availability, not your dinner. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Delivered order matching the list, substitutions within your rules. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Delivery promise missed.** The quoted date was marketing copy, not a committed slot. Recovery: get the committed date/window in the order confirmation, plan the fallback while cancellation is still free, and record the merchant's remedy terms.
- **Wrong item, painful return.** Size, model or specification differs from what was needed. Recovery: check the exact SKU/spec on the confirmation before dispatch where possible, and keep packaging/receipts until the return window closes.
- **Substitution or upsell breaks the brief.** The basket quietly gains a pricier variant, warranty or membership. Recovery: compare the final basket line by line against the brief before paying, remove additions, and require basket read-back on the approval step.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: delivered order matching the list, substitutions within your rules.
- [ ] Approval gate respected: substitution rules are the brief; without them the agent optimises for availability, not your dinner. Confirm the approval you gave matches what was actually executed.
- [ ] Order confirmation matches the approved items, quantities, total and delivery window.
- [ ] Return/refund terms and deadlines are recorded with the order reference.
- [ ] The charge on the statement equals the confirmed total.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- The approval shows the full basket, delivery fees and total; no stored card is charged on a vague 'order it'.
- Delivery address and recipient details are shared only with the merchant fulfilling the order.
- Age-restricted, regulated or high-value goods follow the merchant's verification rules; the agent never works around them.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Shopping-application connection and payment through Link or a credit card are documented for Instinct; which shops are supported is NOT VERIFIED. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: future pricing is unpublished, so the long-run cost of this delegation is NOT VERIFIED.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
