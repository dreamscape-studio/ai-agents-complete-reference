# Boski — Context refresh rules (context-engineering)

[Boski overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Boski

Boski is hosted consumer personal agent, messaging-first, focused on money-saving errands and shopping. This context-engineering guide is written for that shape and ties directly to your baseline price recording work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current baseline price recording setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Name what triggers a refresh: time, topic change, correction.
2. Refresh corrections immediately, summaries on a schedule.
3. Version the context so a bad refresh can be rolled back.
4. Test that a corrected fact stays corrected.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: very new company/product with a major pivot/relaunch in October 2026; independent evidence is thin.

## Evidence of done

- The context refresh rules artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Very new company/product with a major pivot/relaunch in October 2026; independent evidence is thin
- Full value requires trusting it with saved logins, email/calendar and payment methods
- Retailer/site blocking can limit comparison and checkout; some cancellations still need the App Store, a phone call or your confirmation
- Vendor claims are documented claims, not independent tests.
