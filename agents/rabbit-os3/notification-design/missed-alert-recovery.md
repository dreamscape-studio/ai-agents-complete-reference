# rabbit OS3 — Missed alert recovery (notification-design)

[rabbit OS3 overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for rabbit OS3

rabbit OS3 is cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware. This notification-design guide is written for that shape and ties directly to your meeting notes to tasks work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current meeting notes to tasks setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Detect alerts that never reached the user.
2. Replay missed critical alerts with context.
3. Find the failure point: trigger, queue or device.
4. Add a heartbeat so silence itself alerts.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: high-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes.

## Evidence of done

- The missed alert recovery artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes
- Hybrid cloud design: chats, memory and task content pass through rabbit/model provider even when execution is local
- Terms were reported in Sep 2026 as technical preview/beta not for production/regulated/safety-critical use; current status NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
