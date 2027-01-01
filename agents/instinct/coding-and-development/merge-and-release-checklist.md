# Instinct — Merge and release checklist (coding-and-development)

[Instinct overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Instinct

Instinct is closed cloud personal assistant, text and phone first. This coding-and-development guide is written for that shape and ties directly to your email draft approval work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current email draft approval setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm review approval, green CI and no unresolved comments.
2. Check version bump, changelog entry and migration notes are present.
3. Verify no secrets, debug flags or licence-incompatible code slipped in.
4. Tag the release and keep a rollback path ready before announcing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: access has been invite/waitlist controlled; general availability is NOT VERIFIED.

## Evidence of done

- The merge and release checklist artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Access has been invite/waitlist controlled; general availability is NOT VERIFIED
- WhatsApp access is restricted in many countries
- Future pricing is unpublished and may change
- Vendor claims are documented claims, not independent tests.
