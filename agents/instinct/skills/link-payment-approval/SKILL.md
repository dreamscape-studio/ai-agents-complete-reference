---
name: link-payment-approval
description: "Instinct skill: Approving a Link payment. A purchase is ready and payment would go through Link."
---

# Instinct skill: Approving a Link payment

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A purchase is ready and payment would go through Link.

## Inputs to gather first

- Merchant
- Item
- Total including fees and delivery
- Return terms

## Workflow

1. Read the approval request as a contract: merchant, item, total
2. Check the total against the option you approved earlier
3. Confirm delivery address and return window
4. Approve or decline explicitly, then keep the receipt outside the chat

## Approval gate

If the total moved since the quote, the approval resets; ask why before approving the new figure.

## Evidence of done

Approved payment with receipt, or a declined request with the reason recorded

## Instinct-specific notes

Payment through Link or a credit card is documented for Instinct, and it checks before purchases. Whether any virtual-card or single-use-card mechanism is offered is NOT VERIFIED in the sources checked, so do not assume card details are shielded that way. Never paste a full card number, password, or one-time code into a chat.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
