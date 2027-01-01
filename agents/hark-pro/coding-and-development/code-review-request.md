# Hark Pro — Code review request (coding-and-development)

[Hark Pro overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Hark Pro

Hark Pro is closed cloud personal-agent app with a cloud computer-use agent (Handoff). This coding-and-development guide is written for that shape and ties directly to your dentist and optician admin work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current dentist and optician admin setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: usage limits are described only as multiples, not concrete quotas.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Usage limits are described only as multiples, not concrete quotas
- Work happens in Hark's cloud, not solely on your device
- Credential, payment, email and calendar access is a large trust boundary
- Vendor claims are documented claims, not independent tests.
