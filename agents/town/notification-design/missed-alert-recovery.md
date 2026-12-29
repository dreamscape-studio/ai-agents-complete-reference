# Town — Missed alert recovery (notification-design)

[Town overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Town

Town is hosted work-focused personal assistant/agent, one per user, with team plans. This notification-design guide is written for that shape and ties directly to your mcp revocation rehearsal work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current mcp revocation rehearsal setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Detect alerts that never reached the user.
2. Replay missed critical alerts with context.
3. Find the failure point: trigger, queue or device.
4. Add a heartbeat so silence itself alerts.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked.

## Evidence of done

- The missed alert recovery artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked
- Free tier is tightly capped; custom routines/triggers and assistant collaboration are paywalled
- Sign-in documented mainly via Google/Microsoft accounts
- Vendor claims are documented claims, not independent tests.
