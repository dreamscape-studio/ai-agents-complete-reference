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

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
