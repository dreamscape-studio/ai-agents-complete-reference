# Lindy — Code review request (coding-and-development)

[Lindy overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Lindy

Lindy is hosted AI teammate / AI employee for individuals and teams, centred on Slack and connected work tools. This coding-and-development guide is written for that shape and ties directly to your customer success checkins work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current customer success checkins setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat
- No permanent free plan; free credits/trial last 7 days
- Monthly credits expire; heavy research/builds and premium models drain the pool
- Vendor claims are documented claims, not independent tests.
