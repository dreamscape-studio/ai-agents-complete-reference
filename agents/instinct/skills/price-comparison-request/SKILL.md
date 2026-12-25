---
name: price-comparison-request
description: "Instinct skill: Price comparison request. The same item at several sellers, with fees hiding the real price."
---

# Instinct skill: Price comparison request

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

The same item at several sellers, with fees hiding the real price.

## Inputs to gather first

- Exact item and variant
- Sellers to include
- Delivery need
- Warranty importance

## Workflow

1. Force like-for-like comparison: variant, delivery, fees, returns, warranty
2. Ask for the total landed price per seller
3. Require source links you can open
4. Decide, then approve purchase separately

## Approval gate

A comparison is research, not a purchase; the buy step still needs its own approval.

## Evidence of done

Comparison table with landed totals and links, recommendation with reasons

## Instinct-specific notes

Shopping-application connection and payment through Link or a credit card are documented for Instinct; which shops are supported is NOT VERIFIED. Require item, variant, seller, delivery estimate, total including fees, and return terms before approving, because a correct product from the wrong seller is still a failed errand.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
