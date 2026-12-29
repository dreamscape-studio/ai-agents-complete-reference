# Personal.ai — Context leakage test (context-engineering)

[Personal.ai overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Personal.ai

Personal.ai is identity-bound AI memory and personal-intelligence platform: a personal model trained on your own messages and documents, now positioned mainly as MODEL-4 infrastructure for telecom operators. This context-engineering guide is written for that shape and ties directly to your carrier deployment scoping work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current carrier deployment scoping setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Plant a private marker fact in one user's context.
2. Ask from another user, session and channel for that marker.
3. Try indirect asks: summaries, translations, completions.
4. Fix any leak at the boundary, then re-run the whole test.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: no transparent self-serve pricing: the official pricing page publishes no consumer plans; buying is sales-led.

## Evidence of done

- The context leakage test artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- No transparent self-serve pricing: the official pricing page publishes no consumer plans; buying is sales-led
- Consumer product deprioritised in 2026 positioning, which leads with telecom operators
- Document uploads limited to PDF, DOCX, MD and TXT under 10MB
- Vendor claims are documented claims, not independent tests.
