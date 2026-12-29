# OpenAI dots — Shared state design (multi-agent-coordination)

[OpenAI dots overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for OpenAI dots

OpenAI dots is hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser. This multi-agent-coordination guide is written for that shape and ties directly to your customer feedback fixes scoping brief work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current customer feedback fixes scoping brief setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Name one state of record; everything else is a cache.
2. Define who may write which fields.
3. Make writes idempotent so retries do not duplicate.
4. Test concurrent writes from two agents.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: unconfirmed claims are marked NOT VERIFIED.

## Evidence of done

- The shared state design artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- unconfirmed claims are marked NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
