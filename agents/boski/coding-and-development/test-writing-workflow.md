# Boski — Test writing workflow (coding-and-development)

[Boski overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Boski

Boski is hosted consumer personal agent, messaging-first, focused on money-saving errands and shopping. This coding-and-development guide is written for that shape and ties directly to your basket total optimisation work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current basket total optimisation setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the failing test that proves the bug or missing behaviour first.
2. Cover the happy path, one boundary case and one failure case.
3. Run the full relevant suite, not only the new test.
4. Delete or fix flaky tests; a suite nobody trusts protects nothing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: very new company/product with a major pivot/relaunch in October 2026; independent evidence is thin.

## Evidence of done

- The test writing workflow artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Very new company/product with a major pivot/relaunch in October 2026; independent evidence is thin
- Full value requires trusting it with saved logins, email/calendar and payment methods
- Retailer/site blocking can limit comparison and checkout; some cancellations still need the App Store, a phone call or your confirmation
- Vendor claims are documented claims, not independent tests.
