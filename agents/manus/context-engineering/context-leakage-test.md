# Manus — Context leakage test (context-engineering)

[Manus overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Manus

Manus is hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API. This context-engineering guide is written for that shape and ties directly to your email trigger design work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current email trigger design setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Plant a private marker fact in one user's context.
2. Ask from another user, session and channel for that marker.
3. Try indirect asks: summaries, translations, completions.
4. Fix any leak at the boundary, then re-run the whole test.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: credit system with no fixed published per-task price; cost predictability is weak.

## Evidence of done

- The context leakage test artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Credit system with no fixed published per-task price; cost predictability is weak
- Free tier uses a lighter model with low concurrency/automation caps
- 2026 ownership disruption, including a reported data backup/deletion window during the Meta unwind — continuity risk
- Vendor claims are documented claims, not independent tests.
