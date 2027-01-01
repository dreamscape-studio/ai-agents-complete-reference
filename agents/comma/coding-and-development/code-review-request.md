# Comma — Code review request (coding-and-development)

[Comma overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Comma

Comma is hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks. This coding-and-development guide is written for that shape and ties directly to your calendar integration documentation routine work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current calendar integration documentation routine setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan
- No credit rollover; no mid-month tier change for new Personal subscriptions
- Self-hosting shifts availability, upgrades, backups and security to you
- Vendor claims are documented claims, not independent tests.
