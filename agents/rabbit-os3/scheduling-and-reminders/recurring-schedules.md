# rabbit OS3 — Recurring schedules (scheduling-and-reminders)

[rabbit OS3 overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for rabbit OS3

rabbit OS3 is cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware. This scheduling-and-reminders guide is written for that shape and ties directly to your incident response first hour work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current incident response first hour setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. State recurrence in plain words: every weekday, first Monday, each quarter.
2. Set an end condition or review date at creation.
3. Handle month-end and leap dates explicitly.
4. Audit the series after the first month of firings.
5. Apply this with rabbit OS3 to your incident response first hour work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: high-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes.

## Evidence of done

- The recurring schedules artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes
- Hybrid cloud design: chats, memory and task content pass through rabbit/model provider even when execution is local
- Terms were reported in Sep 2026 as technical preview/beta not for production/regulated/safety-critical use; current status NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
