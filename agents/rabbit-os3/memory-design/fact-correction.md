# rabbit OS3 — Fact correction (memory-design)

[rabbit OS3 overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for rabbit OS3

rabbit OS3 is cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware. This memory-design guide is written for that shape and ties directly to your incident response first hour work: use the documented surface, not a demo. Checked 2026-12-27; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current incident response first hour setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List what the agent remembers about you and where each item came from.
2. Correct or delete wrong facts explicitly; confirm the correction stuck.
3. Decide what must never be remembered: secrets, other people's data, one-off details.
4. Export or back up memory where the product allows; note NOT VERIFIED where it does not.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: high-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes
- Hybrid cloud design: chats, memory and task content pass through rabbit/model provider even when execution is local
- Terms were reported in Sep 2026 as technical preview/beta not for production/regulated/safety-critical use; current status NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
