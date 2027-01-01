# Pi — Merge and release checklist (coding-and-development)

[Pi overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Pi

Pi is hosted conversational personal AI companion for web, iPhone and Android, centred on voice conversation, memory and everyday talk. This coding-and-development guide is written for that shape and ties directly to your apology drafting work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current apology drafting setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm review approval, green CI and no unresolved comments.
2. Check version bump, changelog entry and migration notes are present.
3. Verify no secrets, debug flags or licence-incompatible code slipped in.
4. Tag the release and keep a rollback path ready before announcing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: no documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work.

## Evidence of done

- The merge and release checklist artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- No documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work
- No image generation, upload or editing documented in sources checked
- Usage caps and cooldowns for heavy use, with no paid tier to raise them; exact cap NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
