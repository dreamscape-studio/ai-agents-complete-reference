# AutoGPT — Refactoring safely (coding-and-development)

[AutoGPT overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for AutoGPT

AutoGPT is hosted and self-hostable AI-agent platform: specialist AI Experts coordinated by Otto, plus a visual block workflow builder for repeatable agent workflows. This coding-and-development guide is written for that shape and ties directly to your long context experts work: use the documented surface, not a demo. Checked 2027-01-02; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current long context experts setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm tests pass before touching structure, and note the baseline.
2. Change structure only; behaviour changes belong in a separate commit.
3. Refactor in small steps, running tests after each one.
4. Stop and revert the step if behaviour shifts unexpectedly.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: approval caution: Experts can act through connected apps — set per-Expert account access and spending caps before scheduling anything unattended.

## Evidence of done

- The refactoring safely artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Approval caution: Experts can act through connected apps — set per-Expert account access and spending caps before scheduling anything unattended
- Subscription does not cover all execution: scheduled workflow runs consume credit-wallet balance beyond the Pro/Max subscription
- Licence split: the platform is Polyform Shield and cannot be sold as a competing hosted service; only classic and the rest are MIT
- Vendor claims are documented claims, not independent tests.
