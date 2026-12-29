# Ollie — Context leakage test (context-engineering)

[Ollie overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Ollie

Ollie is hosted text-message family/personal assistant — SHUT DOWN effective 2026-11-06. This context-engineering guide is written for that shape and ties directly to your export file organization work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current export file organization setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Plant a private marker fact in one user's context.
2. Ask from another user, session and channel for that marker.
3. Try indirect asks: summaries, translations, completions.
4. Fix any leak at the boundary, then re-run the whole test.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: service is closed; it cannot be adopted as a current product.

## Evidence of done

- The context leakage test artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Service is closed; it cannot be adopted as a current product
- The shutdown is a continuity-risk lesson for hosted agents holding family memory
- (Historical) Message metering could make chatty family use expensive
- Vendor claims are documented claims, not independent tests.
