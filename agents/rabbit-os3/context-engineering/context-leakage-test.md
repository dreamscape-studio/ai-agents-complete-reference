# rabbit OS3 — Context leakage test (context-engineering)

[rabbit OS3 overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for rabbit OS3

rabbit OS3 is cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware. This context-engineering guide is written for that shape and ties directly to your meeting agenda from notes work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current meeting agenda from notes setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Plant a private marker fact in one user's context.
2. Ask from another user, session and channel for that marker.
3. Try indirect asks: summaries, translations, completions.
4. Fix any leak at the boundary, then re-run the whole test.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: high-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes.

## Evidence of done

- The context leakage test artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes
- Hybrid cloud design: chats, memory and task content pass through rabbit/model provider even when execution is local
- Terms were reported in Sep 2026 as technical preview/beta not for production/regulated/safety-critical use; current status NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
