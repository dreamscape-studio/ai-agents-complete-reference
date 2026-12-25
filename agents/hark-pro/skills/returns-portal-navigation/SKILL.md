---
name: hark-pro-returns-portal-navigation
description: Navigate merchant returns portals via Handoff to generate labels and track drop-off deadlines.
---

# Returns Portal Navigation (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Navigate merchant returns portals via Handoff to generate labels and track drop-off deadlines.

## Hark surface
Handoff ordering/returns. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Confirm return window, condition rules and who pays return shipping before starting
2. Generate the label/QR only after approving refund destination (original payment vs credit)
3. Calendar the drop-off deadline and keep tracking number in the Project

## Approval gate
Accepting store credit instead of refund, or paying return shipping above the agreed cap. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Return label reference, tracking number, refund amount and expected date. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Portal defaulting refund to store credit in small print. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
