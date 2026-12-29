# Orbits — Context leakage test (context-engineering)

[Orbits overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Orbits

Orbits is managed household app plus text/group-chat agent; shared Home and private You spaces. This context-engineering guide is written for that shape and ties directly to your invite code household onboarding work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current invite code household onboarding setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Plant a private marker fact in one user's context.
2. Ask from another user, session and channel for that marker.
3. Try indirect asks: summaries, translations, completions.
4. Fix any leak at the boundary, then re-run the whole test.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: users must be at least 18 (or legal age in their jurisdiction) under the terms..

## Evidence of done

- The context leakage test artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Users must be at least 18 (or legal age in their jurisdiction) under the terms.
- Text features process registered phone numbers only.
- No public agent API.
- Vendor claims are documented claims, not independent tests.
