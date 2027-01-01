# Lindy — Merge and release checklist (coding-and-development)

[Lindy overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Lindy

Lindy is hosted AI teammate / AI employee for individuals and teams, centred on Slack and connected work tools. This coding-and-development guide is written for that shape and ties directly to your escalation to human work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current escalation to human setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm review approval, green CI and no unresolved comments.
2. Check version bump, changelog entry and migration notes are present.
3. Verify no secrets, debug flags or licence-incompatible code slipped in.
4. Tag the release and keep a rollback path ready before announcing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat.

## Evidence of done

- The merge and release checklist artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat
- No permanent free plan; free credits/trial last 7 days
- Monthly credits expire; heavy research/builds and premium models drain the pool
- Vendor claims are documented claims, not independent tests.
