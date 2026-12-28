# goose — Handoff quality check (human-handoff)

[goose overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for goose

goose is open-source local general-purpose AI agent with desktop app, CLI and API, MCP-native and model-agnostic. This human-handoff guide is written for that shape and ties directly to your apache licence use work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current apache licence use setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Name the triggers that move work to a human: money, identity, safety, repeated failure.
2. Package context: goal, evidence so far, open questions, deadline.
3. State exactly what is done, what is partial and what must not be repeated.
4. Confirm the human accepted; an unaccepted handoff is still your open item.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: it can run real shell commands: wrong approvals can damage files or leak data; review before allowing.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- It can run real shell commands: wrong approvals can damage files or leak data; review before allowing
- Quality and cost depend entirely on the model you connect; local models may be weaker
- No hosted service: installation, updates and provider keys are yours to manage
- Vendor claims are documented claims, not independent tests.
