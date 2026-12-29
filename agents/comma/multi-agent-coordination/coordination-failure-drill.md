# Comma — Coordination failure drill (multi-agent-coordination)

[Comma overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Comma

Comma is hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks. This multi-agent-coordination guide is written for that shape and ties directly to your credit budgeting work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current credit budgeting setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Kill one agent mid-task and watch recovery.
2. Feed one agent stale state and check detection.
3. Verify no double-send or double-pay during recovery.
4. Write the drill results into the runbook.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan.

## Evidence of done

- The coordination failure drill artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan
- No credit rollover; no mid-month tier change for new Personal subscriptions
- Self-hosting shifts availability, upgrades, backups and security to you
- Vendor claims are documented claims, not independent tests.
