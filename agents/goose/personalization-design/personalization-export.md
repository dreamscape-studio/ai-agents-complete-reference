# goose — Personalization export (personalization-design)

[goose overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for goose

goose is open-source local general-purpose AI agent with desktop app, CLI and API, MCP-native and model-agnostic. This personalization-design guide is written for that shape and ties directly to your aaif governance work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current aaif governance setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Export preferences in a readable, portable format.
2. Include inferred items, labelled as inferred.
3. Test re-import into a clean profile.
4. Date the export; stale profiles mislead.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: it can run real shell commands: wrong approvals can damage files or leak data; review before allowing.

## Evidence of done

- The personalization export artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- It can run real shell commands: wrong approvals can damage files or leak data; review before allowing
- Quality and cost depend entirely on the model you connect; local models may be weaker
- No hosted service: installation, updates and provider keys are yours to manage
- Vendor claims are documented claims, not independent tests.
