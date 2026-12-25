# Instinct prompt: Duplicate charge check

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

Two similar statement lines; holds are not duplicates.

## Copy-ready prompt

```text
My statement shows [merchant] charges of [amounts] on [dates]. Match each to an order confirmation, tell me which are authorisation holds and which settled, and whether any is a true duplicate. Do not dispute anything yet.
```

## Fill-ins explained

- Statement lines
- Confirmations you hold

## What a good reply contains

Each charge matched and classified, duplicate identified or ruled out.

## If the reply is vague

Dispute only the true duplicate, with the timeline attached.

## Instinct-specific notes

Sorting out and paying bills after your approval is a documented Instinct capability, with payment through Link or a credit card. The approval is the product: never convert it into a standing blank cheque. Require the payee, account reference (last digits only), amount, due date, and a payment confirmation you can match to your own statement.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
