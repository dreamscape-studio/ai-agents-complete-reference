# Instinct prompt: Compare landed prices

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

Fees and delivery decide the real price.

## Copy-ready prompt

```text
Compare [exact item and variant] across [sellers]. For each: item price, delivery, fees, total landed price, delivery time, return terms, warranty. Give me source links I can open and recommend one with reasons. Do not buy yet.
```

## Fill-ins explained

- Exact variant
- Sellers
- Warranty importance

## What a good reply contains

Landed totals with links and a reasoned recommendation.

## If the reply is vague

If variants differ between sellers, the comparison is invalid; force exact matches.

## Instinct-specific notes

Shopping-application connection and payment through Link or a credit card are documented for Instinct; which shops are supported is NOT VERIFIED. Require item, variant, seller, delivery estimate, total including fees, and return terms before approving, because a correct product from the wrong seller is still a failed errand.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
