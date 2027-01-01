# Boski — Merge and release checklist (coding-and-development)

[Boski overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Boski

Boski is hosted consumer personal agent, messaging-first, focused on money-saving errands and shopping. This coding-and-development guide is written for that shape and ties directly to your bill savings verification work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current bill savings verification setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm review approval, green CI and no unresolved comments.
2. Check version bump, changelog entry and migration notes are present.
3. Verify no secrets, debug flags or licence-incompatible code slipped in.
4. Tag the release and keep a rollback path ready before announcing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: very new company/product with a major pivot/relaunch in October 2026; independent evidence is thin.

## Evidence of done

- The merge and release checklist artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Very new company/product with a major pivot/relaunch in October 2026; independent evidence is thin
- Full value requires trusting it with saved logins, email/calendar and payment methods
- Retailer/site blocking can limit comparison and checkout; some cancellations still need the App Store, a phone call or your confirmation
- Vendor claims are documented claims, not independent tests.
