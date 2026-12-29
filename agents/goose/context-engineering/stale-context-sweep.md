# goose — Stale context sweep (context-engineering)

[goose overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for goose

goose is open-source local general-purpose AI agent with desktop app, CLI and API, MCP-native and model-agnostic. This context-engineering guide is written for that shape and ties directly to your windows setup work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current windows setup setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List facts older than their review date.
2. Verify, update or delete each one explicitly.
3. Check summaries for facts deleted at the source.
4. Schedule the next sweep before closing this one.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: it can run real shell commands: wrong approvals can damage files or leak data; review before allowing.

## Evidence of done

- The stale context sweep artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- It can run real shell commands: wrong approvals can damage files or leak data; review before allowing
- Quality and cost depend entirely on the model you connect; local models may be weaker
- No hosted service: installation, updates and provider keys are yours to manage
- Vendor claims are documented claims, not independent tests.
