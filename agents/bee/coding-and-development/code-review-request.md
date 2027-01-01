# Bee — Code review request (coding-and-development)

[Bee overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Bee

Bee is wearable personal AI (Frontier wristband/clip and Eclipse phone attachment) that transcribes conversations in real time and builds searchable memory, summaries, insights and to-dos. This coding-and-development guide is written for that shape and ties directly to your frontier setup work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current frontier setup setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: recording-consent law is your responsibility; bystanders may not notice the LED in two-party-consent jurisdictions.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Recording-consent law is your responsibility; bystanders may not notice the LED in two-party-consent jurisdictions
- Requires Bee hardware purchase; no phone-only free tier verified
- Free Basic history is only 14 days; unlimited memory and integrations need Pro
- Vendor claims are documented claims, not independent tests.
