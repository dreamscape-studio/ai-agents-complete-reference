# Boski — Code review request (coding-and-development)

[Boski overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Boski

Boski is hosted consumer personal agent, messaging-first, focused on money-saving errands and shopping. This coding-and-development guide is written for that shape and ties directly to your baseline price recording work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current baseline price recording setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: very new company/product with a major pivot/relaunch in October 2026; independent evidence is thin.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Very new company/product with a major pivot/relaunch in October 2026; independent evidence is thin
- Full value requires trusting it with saved logins, email/calendar and payment methods
- Retailer/site blocking can limit comparison and checkout; some cancellations still need the App Store, a phone call or your confirmation
- Vendor claims are documented claims, not independent tests.
