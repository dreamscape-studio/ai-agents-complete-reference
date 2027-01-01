# Orbits — Merge and release checklist (coding-and-development)

[Orbits overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Orbits

Orbits is managed household app plus text/group-chat agent; shared Home and private You spaces. This coding-and-development guide is written for that shape and ties directly to your ios widget setup work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current ios widget setup setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm review approval, green CI and no unresolved comments.
2. Check version bump, changelog entry and migration notes are present.
3. Verify no secrets, debug flags or licence-incompatible code slipped in.
4. Tag the release and keep a rollback path ready before announcing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: users must be at least 18 (or legal age in their jurisdiction) under the terms..

## Evidence of done

- The merge and release checklist artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Users must be at least 18 (or legal age in their jurisdiction) under the terms.
- Text features process registered phone numbers only.
- No public agent API.
- Vendor claims are documented claims, not independent tests.
