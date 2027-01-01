# Granola — Feature implementation plan (coding-and-development)

[Granola overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Granola

Granola is bot-free AI notepad for meetings that transcribes device audio in the background, enhances your own rough notes, and lets you chat and search across meetings. This coding-and-development guide is written for that shape and ties directly to your hipaa workspace needs work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current hipaa workspace needs setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: consent for transcription is your responsibility and varies by jurisdiction; notify participants.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Consent for transcription is your responsibility and varies by jurisdiction; notify participants
- Free Basic history is capped at 30 days; older notes need a paid plan
- Business is billed monthly only, per workspace seat; every active member is a seat
- Vendor claims are documented claims, not independent tests.
