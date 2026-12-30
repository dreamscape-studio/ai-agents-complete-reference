# Letta — Deadline tracking (scheduling-and-reminders)

[Letta overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Letta

Letta is a stateful, self-improving personal-agent harness with persistent memory and identity, proactive schedules and messaging channels, hosted or fully local/self-hosted. This scheduling-and-reminders guide is written for that shape and ties directly to your local inference backends work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current local inference backends setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Track the deadline, the owner and the next checkpoint separately.
2. Warn early enough to act, not at the deadline itself.
3. Escalate silence: no checkpoint update is itself a signal.
4. Close or renegotiate deadlines explicitly, never let them rot.
5. Apply this with Letta to your local inference backends work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly).

## Evidence of done

- The deadline tracking artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly)
- Fast-moving product: MemGPT/V1-era tutorials are stale and AgentFile export/import was removed
- Free tier includes no model usage: bring your own API keys or buy credits
- Vendor claims are documented claims, not independent tests.
