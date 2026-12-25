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

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
