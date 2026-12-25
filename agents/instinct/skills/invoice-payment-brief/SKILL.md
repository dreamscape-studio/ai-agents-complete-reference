---
name: invoice-payment-brief
description: "Instinct skill: Invoice payment brief. A tradesperson or freelancer invoice needs paying correctly and provably."
---

# Instinct skill: Invoice payment brief

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A tradesperson or freelancer invoice needs paying correctly and provably.

## Inputs to gather first

- Invoice document
- Agreed quote
- Work completion status
- Payee details from a trusted source

## Workflow

1. Match invoice to quote and to work actually done
2. Verify payee bank details through a channel you already trust, not only the invoice itself
3. Approve amount and payee together
4. File the confirmation with the invoice

## Approval gate

Changed bank details on an invoice are a classic fraud pattern; verify out of band before approving.

## Evidence of done

Payment confirmation filed against the matched invoice

## Instinct-specific notes

Sorting out and paying bills after your approval is a documented Instinct capability, with payment through Link or a credit card. The approval is the product: never convert it into a standing blank cheque. Require the payee, account reference (last digits only), amount, due date, and a payment confirmation you can match to your own statement.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
