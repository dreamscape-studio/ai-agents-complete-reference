# OpenClaw — Overfitting check (personalization-design)

[OpenClaw overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for OpenClaw

OpenClaw is open-source, self-hosted personal-agent platform (MIT). This personalization-design guide is written for that shape and ties directly to your hosted vs local routing work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current hosted vs local routing setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Replay last month's exceptions against current rules.
2. Flag rules born from a single incident.
3. Require two independent signals before a rule hardens.
4. Sunset rules that have not fired in a quarter.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: you own installation, updates, configuration, backups and security hardening.

## Evidence of done

- The overfitting check artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- You own installation, updates, configuration, backups and security hardening
- Broad host/account access means mistakes or compromise can affect files, credentials, messages and connected services
- Prompt injection through email, webpages and messages is a documented risk
- Vendor claims are documented claims, not independent tests.
