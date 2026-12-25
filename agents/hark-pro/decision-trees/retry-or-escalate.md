# Retry, Escalate or Stop?

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Summary
After a Hark task fails.

## Decision path
Answer top to bottom; first matching branch wins.

- Payment/booking failed: stop, report, no blind retry
- Site changed layout: one supervised retry
- Wrong recipient/message: incident process
- Repeated same failure: change rule or go manual
- Money affected: merchant contact first

## Hark Pro grounding
This item uses only documented surfaces from [capabilities](../capabilities.md): Handoff cloud browser for website research, ordering, forms and booking; Projects; custom Panels; proactive Action Buttons; persistent memory; approval checks; encrypted vault; channels and integrations in [channels and integrations](../channels-and-integrations.md); dated pricing in [pricing and limits](../pricing-and-limits.md). Anything beyond that is NOT VERIFIED.

## Risk / watch out
Blind retries double-charge.

[All decision-trees](README.md) | [Overview](../README.md)
