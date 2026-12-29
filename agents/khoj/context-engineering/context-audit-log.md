# Khoj — Context audit log (context-engineering)

[Khoj overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Khoj

Khoj is self-hosted open-source personal AI second brain over your documents and the web, with custom agents and scheduled automations. This context-engineering guide is written for that shape and ties directly to your agpl compliance work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current agpl compliance setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Log what context was sent, to which model, when.
2. Keep logs free of secrets; hash sensitive payloads.
3. Review a sample weekly for surprise inclusions.
4. Set a retention limit and delete on schedule.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali.

## Evidence of done

- The context audit log artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali
- Khoj Cloud is shut down; self-hosting means you run, secure, back up and upgrade the server
- AGPL-3.0 copyleft: network-facing modified deployments must offer source; unsuitable for closed embedding without advice
- Vendor claims are documented claims, not independent tests.
