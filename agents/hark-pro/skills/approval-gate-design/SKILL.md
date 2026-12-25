---
name: hark-pro-approval-gate-design
description: Decide in advance which Hark actions need a yes, so approval checks protect money and reputation without nagging.
---

# Approval Gate Design (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Decide in advance which Hark actions need a yes, so approval checks protect money and reputation without nagging.

## Hark surface
Standing rules in the main conversation. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Sort actions into act-alone, ask-first and never: reading and drafting alone; spending, sending and booking ask-first; credential changes never
2. Set a money threshold below which ask-first still applies for first-time merchants
3. Write the rule where Hark can repeat it back verbatim

## Approval gate
Any exception to the written rule, requested in the moment. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
The repeated-back rule text and one worked example per tier. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Thresholds so low that the user starts approving reflexively, which defeats the gate. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
