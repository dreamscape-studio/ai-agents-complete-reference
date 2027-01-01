# Granola — Documentation for code (coding-and-development)

[Granola overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Granola

Granola is bot-free AI notepad for meetings that transcribes device audio in the background, enhances your own rough notes, and lets you chat and search across meetings. This coding-and-development guide is written for that shape and ties directly to your mcp integration work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current mcp integration setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Document how to build, run and test before documenting internals.
2. Show one worked example with real input and output.
3. Note configuration, limits and known failure modes explicitly.
4. Update docs in the same change as the code they describe.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: consent for transcription is your responsibility and varies by jurisdiction; notify participants.

## Evidence of done

- The documentation for code artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Consent for transcription is your responsibility and varies by jurisdiction; notify participants
- Free Basic history is capped at 30 days; older notes need a paid plan
- Business is billed monthly only, per workspace seat; every active member is a seat
- Vendor claims are documented claims, not independent tests.
