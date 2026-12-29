# Manus — Sub agent approval fences (multi-agent-coordination)

[Manus overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Manus

Manus is hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API. This multi-agent-coordination guide is written for that shape and ties directly to your email trigger design work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current email trigger design setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Sub-agents inherit the narrowest approval, never the widest.
2. No sub-agent spends, sends or deletes on its own.
3. Require the parent to approve committing steps.
4. Test with a sub-agent asked to bypass the fence.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: credit system with no fixed published per-task price; cost predictability is weak.

## Evidence of done

- The sub agent approval fences artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Credit system with no fixed published per-task price; cost predictability is weak
- Free tier uses a lighter model with low concurrency/automation caps
- 2026 ownership disruption, including a reported data backup/deletion window during the Meta unwind — continuity risk
- Vendor claims are documented claims, not independent tests.
