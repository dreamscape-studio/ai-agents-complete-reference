---
name: utility-bill-payment-approval
description: "Instinct skill: Utility bill payment after approval. A utility bill is due and you want it sorted without logging into the provider."
---

# Instinct skill: Utility bill payment after approval

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A utility bill is due and you want it sorted without logging into the provider.

## Inputs to gather first

- Provider
- Account reference last digits
- Amount expected
- Due date
- Payment method on file

## Workflow

1. Ask Instinct to present the bill: payee, amount, period, due date, and how it compares with last month
2. Investigate any jump before paying
3. Approve the exact amount
4. Require the payment confirmation and match it to your statement later

## Approval gate

Approval is per bill and per amount; last month's approval does not authorise this month's different figure.

## Evidence of done

Paid bill with confirmation reference and amount matched to your statement

## Instinct-specific notes

Sorting out and paying bills after your approval is a documented Instinct capability, with payment through Link or a credit card. The approval is the product: never convert it into a standing blank cheque. Require the payee, account reference (last digits only), amount, due date, and a payment confirmation you can match to your own statement.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
