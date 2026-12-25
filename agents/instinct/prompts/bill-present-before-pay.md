# Instinct prompt: Present the bill before paying

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

The approval pause is where billing errors get caught.

## Copy-ready prompt

```text
My [provider] bill is due [date]. Present it before paying: payee, amount, billing period, due date, and how it compares with last month. If it jumped more than [threshold], explain why before I approve. After I approve the exact amount, pay and send the confirmation reference.
```

## Fill-ins explained

- Provider
- Expected amount
- Jump threshold

## What a good reply contains

Bill presented with comparison, then confirmation reference after approval.

## If the reply is vague

If the amount differs from what you approved, stop and ask why before any retry.

## Instinct-specific notes

Sorting out and paying bills after your approval is a documented Instinct capability, with payment through Link or a credit card. The approval is the product: never convert it into a standing blank cheque. Require the payee, account reference (last digits only), amount, due date, and a payment confirmation you can match to your own statement.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
