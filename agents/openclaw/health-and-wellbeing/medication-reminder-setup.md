# OpenClaw — Medication reminder setup (health-and-wellbeing)

[OpenClaw overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for OpenClaw

OpenClaw is open-source, self-hosted personal-agent platform (MIT). This health-and-wellbeing guide is written for that shape and ties directly to your config snapshot before upgrade work: use the documented surface, not a demo. Checked 2027-01-02; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current config snapshot before upgrade setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Copy the schedule from the prescription label, not from memory.
2. Set reminders with a buffer before each dose.
3. Decide what a missed-dose note should say; never improvise doses.
4. Review weekly and report side effects to your clinician.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: you own installation, updates, configuration, backups and security hardening.

## Evidence of done

- The medication reminder setup artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- You own installation, updates, configuration, backups and security hardening
- Broad host/account access means mistakes or compromise can affect files, credentials, messages and connected services
- Prompt injection through email, webpages and messages is a documented risk
- Vendor claims are documented claims, not independent tests.
