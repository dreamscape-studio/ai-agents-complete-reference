---
name: delivery-problem-chase
description: "Instinct skill: Delivery problem chase. A parcel is late, lost, or marked delivered but absent."
---

# Instinct skill: Delivery problem chase

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A parcel is late, lost, or marked delivered but absent.

## Inputs to gather first

- Order and tracking references
- Promised date
- Delivery address
- Merchant contact

## Workflow

1. Reconstruct the timeline from tracking and confirmations
2. Draft the merchant message with facts and the remedy you want
3. Approve before sending
4. Escalate to the payment dispute route if the merchant stalls

## Approval gate

Do not let a chase accept a remedy you did not choose; state refund or resend explicitly.

## Evidence of done

Parcel located, resent, or refunded, with the trail documented

## Instinct-specific notes

Shopping-application connection and payment through Link or a credit card are documented for Instinct; which shops are supported is NOT VERIFIED. Require item, variant, seller, delivery estimate, total including fees, and return terms before approving, because a correct product from the wrong seller is still a failed errand.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
