# AutoGPT — Test writing workflow (coding-and-development)

[AutoGPT overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for AutoGPT

AutoGPT is hosted and self-hostable AI-agent platform: specialist AI Experts coordinated by Otto, plus a visual block workflow builder for repeatable agent workflows. This coding-and-development guide is written for that shape and ties directly to your mcp server integration work: use the documented surface, not a demo. Checked 2027-01-02; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current mcp server integration setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the failing test that proves the bug or missing behaviour first.
2. Cover the happy path, one boundary case and one failure case.
3. Run the full relevant suite, not only the new test.
4. Delete or fix flaky tests; a suite nobody trusts protects nothing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: approval caution: Experts can act through connected apps — set per-Expert account access and spending caps before scheduling anything unattended.

## Evidence of done

- The test writing workflow artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Approval caution: Experts can act through connected apps — set per-Expert account access and spending caps before scheduling anything unattended
- Subscription does not cover all execution: scheduled workflow runs consume credit-wallet balance beyond the Pro/Max subscription
- Licence split: the platform is Polyform Shield and cannot be sold as a competing hosted service; only classic and the rest are MIT
- Vendor claims are documented claims, not independent tests.
