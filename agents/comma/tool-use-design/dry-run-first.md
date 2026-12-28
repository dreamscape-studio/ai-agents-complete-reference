# Comma — Dry run first (tool-use-design)

[Comma overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Comma

Comma is hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks. This tool-use-design guide is written for that shape and ties directly to your calendar integration documentation routine work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current calendar integration documentation routine setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List every tool the agent may call and what each can change, spend or send.
2. Grant the narrowest tool that does the job; read-only before write access.
3. Dry-run or preview before any tool call that commits, sends or deletes.
4. Verify tool output against a primary source before acting on it.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan
- No credit rollover; no mid-month tier change for new Personal subscriptions
- Self-hosting shifts availability, upgrades, backups and security to you
- Vendor claims are documented claims, not independent tests.
