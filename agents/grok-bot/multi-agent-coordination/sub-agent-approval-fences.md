# Grok Bot — Sub agent approval fences (multi-agent-coordination)

[Grok Bot overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Grok Bot

Grok Bot is closed cloud agent product: named Bots on a persistent shared cloud computer. This multi-agent-coordination guide is written for that shape and ties directly to your code review bot skill work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current code review bot skill setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Sub-agents inherit the narrowest approval, never the widest.
2. No sub-agent spends, sends or deletes on its own.
3. Require the parent to approve committing steps.
4. Test with a sub-agent asked to bypass the fence.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: no free or Plus access to Grok Bot.

## Evidence of done

- The sub agent approval fences artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- No free or Plus access to Grok Bot
- All personal Bots share one computer, files and sign-ins — separate Bots are not a security boundary
- Shared weekly usage pool can be consumed by other Grok activity
- Vendor claims are documented claims, not independent tests.
