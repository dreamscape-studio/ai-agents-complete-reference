# Instinct prompt: Where is my parcel?

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Situation

Late, lost, or marked delivered but absent.

## Copy-ready prompt

```text
My order [reference], tracking [number], was due [date] to [address] and has not arrived. Reconstruct the timeline, draft a message to the merchant stating the facts and the remedy I want ([refund/resend]), and show me the draft before sending.
```

## Fill-ins explained

- References
- Promised date
- Remedy

## What a good reply contains

Timeline and approved merchant message with remedy stated.

## If the reply is vague

If the merchant stalls, escalate to the payment dispute route with the trail.

## Instinct-specific notes

Shopping-application connection and payment through Link or a credit card are documented for Instinct; which shops are supported is NOT VERIFIED. Require item, variant, seller, delivery estimate, total including fees, and return terms before approving, because a correct product from the wrong seller is still a failed errand.


---

[Back to prompts index](../prompts/README.md) | [Instinct overview](../README.md)
