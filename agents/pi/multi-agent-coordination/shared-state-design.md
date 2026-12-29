# Pi — Shared state design (multi-agent-coordination)

[Pi overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Pi

Pi is hosted conversational personal AI companion for web, iPhone and Android, centred on voice conversation, memory and everyday talk. This multi-agent-coordination guide is written for that shape and ties directly to your travel talk work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current travel talk setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Name one state of record; everything else is a cache.
2. Define who may write which fields.
3. Make writes idempotent so retries do not duplicate.
4. Test concurrent writes from two agents.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: no documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work.

## Evidence of done

- The shared state design artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- No documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work
- No image generation, upload or editing documented in sources checked
- Usage caps and cooldowns for heavy use, with no paid tier to raise them; exact cap NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
