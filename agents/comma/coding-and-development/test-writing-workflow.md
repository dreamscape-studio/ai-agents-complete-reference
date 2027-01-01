# Comma — Test writing workflow (coding-and-development)

[Comma overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Comma

Comma is hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks. This coding-and-development guide is written for that shape and ties directly to your claude code worker deep dive routine work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current claude code worker deep dive routine setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the failing test that proves the bug or missing behaviour first.
2. Cover the happy path, one boundary case and one failure case.
3. Run the full relevant suite, not only the new test.
4. Delete or fix flaky tests; a suite nobody trusts protects nothing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan.

## Evidence of done

- The test writing workflow artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan
- No credit rollover; no mid-month tier change for new Personal subscriptions
- Self-hosting shifts availability, upgrades, backups and security to you
- Vendor claims are documented claims, not independent tests.
