# Instinct prompt: Match and pay this invoice

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

Quote, work done, and invoice must agree before money moves.

## Copy-ready prompt

```text
Here is an invoice from [payee] for [amount]; the agreed quote was [quote] and the work status is [status]. Check the invoice against the quote, flag differences, and confirm the payee details match what I already trust. I approve amount and payee together before payment.
```

## Fill-ins explained

- Invoice
- Quote
- Work status

## What a good reply contains

Match report with differences flagged, awaiting joint approval.

## If the reply is vague

Changed bank details mean verify out of band first, however urgent the invoice sounds.

## Instinct-specific notes

Sorting out and paying bills after your approval is a documented Instinct capability, with payment through Link or a credit card. The approval is the product: never convert it into a standing blank cheque. Require the payee, account reference (last digits only), amount, due date, and a payment confirmation you can match to your own statement.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
