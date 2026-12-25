---
name: credit-card-purchase-gate
description: "Instinct skill: Credit-card purchase gate. A larger purchase would go on a connected credit card."
---

# Instinct skill: Credit-card purchase gate

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A larger purchase would go on a connected credit card.

## Inputs to gather first

- Item and seller
- Total
- Warranty and returns
- Statement date and credit limit headroom

## Workflow

1. Require seller identity and return terms, not just price
2. Check the purchase against your monthly ceiling
3. Consider chargeback rights and keep the order confirmation
4. Approve with the total restated in your reply

## Approval gate

Your approval message should restate the amount; a bare 'yes' approves whatever was last mentioned.

## Evidence of done

Purchase confirmation with seller, total, and return terms on record

## Instinct-specific notes

Payment through Link or a credit card is documented for Instinct, and it checks before purchases. Whether any virtual-card or single-use-card mechanism is offered is NOT VERIFIED in the sources checked, so do not assume card details are shielded that way. Never paste a full card number, password, or one-time code into a chat.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
