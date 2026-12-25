---
name: hark-pro-vault-hygiene-review
description: Keep the encrypted credential/payment vault minimal: only what Handoff genuinely needs, reviewed on a schedule.
---

# Vault Hygiene Review (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Keep the encrypted credential/payment vault minimal: only what Handoff genuinely needs, reviewed on a schedule.

## Hark surface
Encrypted vault (per Hark). Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. List which sites have stored credentials and which tasks actually used them
2. Remove credentials for one-off merchants after the order completes
3. Confirm which payment method Handoff would use by default before any checkout

## Approval gate
Adding a new card or credential, and any use of a stored credential on a new site. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Vault inventory with last-used purpose and removals confirmed. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Storing credentials 'just in case' until the vault becomes a single point of compromise. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
