# Instinct prompt: Order approval check

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

The final check before a shopping order is placed.

## Copy-ready prompt

```text
Before ordering [item] from [seller], show me: exact variant, quantity, total including delivery and fees, delivery date, delivery address, and return terms. I approve the exact total; if it changes, ask again. Send the order confirmation when placed.
```

## Fill-ins explained

- Item and variant
- Price ceiling
- Delivery need date

## What a good reply contains

Approval request with every cost and term, then confirmation after approval.

## If the reply is vague

Which shopping applications are supported is NOT VERIFIED; confirm coverage first.

## Instinct-specific notes

Shopping-application connection and payment through Link or a credit card are documented for Instinct; which shops are supported is NOT VERIFIED. Require item, variant, seller, delivery estimate, total including fees, and return terms before approving, because a correct product from the wrong seller is still a failed errand.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
