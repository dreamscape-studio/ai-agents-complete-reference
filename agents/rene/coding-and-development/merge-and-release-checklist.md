# Rene — Merge and release checklist (coding-and-development)

[Rene overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Rene

Rene is hosted messaging personal agent, currently positioned as a personal health/life-planning agent. This coding-and-development guide is written for that shape and ties directly to your habit anchor design work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current habit anchor design setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm review approval, green CI and no unresolved comments.
2. Check version bump, changelog entry and migration notes are present.
3. Verify no secrets, debug flags or licence-incompatible code slipped in.
4. Tag the release and keep a rollback path ready before announcing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: paid pricing, free limits, credits and entitlements are not clearly published on the official website.

## Evidence of done

- The merge and release checklist artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Paid pricing, free limits, credits and entitlements are not clearly published on the official website
- Terms describe Rene as new/experimental; features may change or be removed
- Outputs can be incomplete or inaccurate; not a substitute for medical, legal, financial, safety or emergency advice
- Vendor claims are documented claims, not independent tests.
