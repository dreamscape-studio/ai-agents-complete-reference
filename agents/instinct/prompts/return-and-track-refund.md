# Instinct prompt: Return it and track the refund

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

Parcel tracking and refund tracking are separate jobs.

## Copy-ready prompt

```text
Arrange the return of [item], order [reference], reason [reason]. Confirm the return window, who pays return shipping, and how I get the label. Track the parcel and the refund separately, and chase if the refund misses [promised date]. I want [refund/exchange].
```

## Fill-ins explained

- Reference
- Reason
- Remedy wanted

## What a good reply contains

Return instructions in writing, tracking, and refund status until landed.

## If the reply is vague

Photograph item and packaging before sending; condition disputes need evidence.

## Instinct-specific notes

Shopping-application connection and payment through Link or a credit card are documented for Instinct; which shops are supported is NOT VERIFIED. Require item, variant, seller, delivery estimate, total including fees, and return terms before approving, because a correct product from the wrong seller is still a failed errand.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
