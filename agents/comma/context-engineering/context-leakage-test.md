# Comma — Context leakage test (context-engineering)

[Comma overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Comma

Comma is hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks. This context-engineering guide is written for that shape and ties directly to your comma skill authoring work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current comma skill authoring setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Plant a private marker fact in one user's context.
2. Ask from another user, session and channel for that marker.
3. Try indirect asks: summaries, translations, completions.
4. Fix any leak at the boundary, then re-run the whole test.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan.

## Evidence of done

- The context leakage test artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan
- No credit rollover; no mid-month tier change for new Personal subscriptions
- Self-hosting shifts availability, upgrades, backups and security to you
- Vendor claims are documented claims, not independent tests.
