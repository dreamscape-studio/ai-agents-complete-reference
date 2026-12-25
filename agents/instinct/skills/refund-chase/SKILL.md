---
name: refund-chase
description: "Instinct skill: Refund chase. A refund was promised and has not landed."
---

# Instinct skill: Refund chase

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A refund was promised and has not landed.

## Inputs to gather first

- Order or booking reference
- Promised amount and date
- Merchant contact
- Payment method used

## Workflow

1. Reconstruct the promise from confirmations
2. Draft a chase citing reference, amount, and promised date
3. Approve before sending
4. Escalate to your card issuer's dispute process if the merchant stalls past a stated deadline

## Approval gate

Do not accept store credit as a refund unless you choose it; say so in the first chase.

## Evidence of done

Refund received or a formal dispute opened with evidence attached

## Instinct-specific notes

Sorting out and paying bills after your approval is a documented Instinct capability, with payment through Link or a credit card. The approval is the product: never convert it into a standing blank cheque. Require the payee, account reference (last digits only), amount, due date, and a payment confirmation you can match to your own statement.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
