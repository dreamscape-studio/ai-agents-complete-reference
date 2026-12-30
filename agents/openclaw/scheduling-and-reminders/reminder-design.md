# OpenClaw — Reminder design (scheduling-and-reminders)

[OpenClaw overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for OpenClaw

OpenClaw is open-source, self-hosted personal-agent platform (MIT). This scheduling-and-reminders guide is written for that shape and ties directly to your gateway host sizing work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current gateway host sizing setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Name what fires, when, in which timezone, and who receives it.
2. Write the reminder text so it still makes sense weeks later.
3. Decide the repeat rule before the first firing, not after.
4. Test one firing end to end on the real device.
5. Apply this with OpenClaw to your gateway host sizing work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: you own installation, updates, configuration, backups and security hardening.

## Evidence of done

- The reminder design artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- You own installation, updates, configuration, backups and security hardening
- Broad host/account access means mistakes or compromise can affect files, credentials, messages and connected services
- Prompt injection through email, webpages and messages is a documented risk
- Vendor claims are documented claims, not independent tests.
