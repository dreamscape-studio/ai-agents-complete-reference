---
name: hark-pro-panel-spec-writing
description: Describe a custom Panel precisely enough that the generated mini-app shows the right numbers first.
---

# Panel Spec Writing (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Describe a custom Panel precisely enough that the generated mini-app shows the right numbers first.

## Hark surface
Custom Panels. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Name the data source, refresh expectation and the single number that matters most
2. Specify empty-state and stale-data behaviour, not just the happy view
3. List what the Panel must never do, such as placing orders from a tap

## Approval gate
Connecting a new data source (for example Strava, Spotify or Venmo examples named by Hark) to feed the Panel. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Panel description, data source, and a check that displayed values match the source app. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
A Panel that looks live but silently shows cached values; demand a visible updated-at time. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
