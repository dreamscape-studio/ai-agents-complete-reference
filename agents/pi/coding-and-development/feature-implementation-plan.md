# Pi — Feature implementation plan (coding-and-development)

[Pi overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Pi

Pi is hosted conversational personal AI companion for web, iPhone and Android, centred on voice conversation, memory and everyday talk. This coding-and-development guide is written for that shape and ties directly to your todo list talk work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current todo list talk setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: no documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- No documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work
- No image generation, upload or editing documented in sources checked
- Usage caps and cooldowns for heavy use, with no paid tier to raise them; exact cap NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
