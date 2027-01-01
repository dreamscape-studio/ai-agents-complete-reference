# Bee — Documentation for code (coding-and-development)

[Bee overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Bee

Bee is wearable personal AI (Frontier wristband/clip and Eclipse phone attachment) that transcribes conversations in real time and builds searchable memory, summaries, insights and to-dos. This coding-and-development guide is written for that shape and ties directly to your health integration work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current health integration setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Document how to build, run and test before documenting internals.
2. Show one worked example with real input and output.
3. Note configuration, limits and known failure modes explicitly.
4. Update docs in the same change as the code they describe.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: recording-consent law is your responsibility; bystanders may not notice the LED in two-party-consent jurisdictions.

## Evidence of done

- The documentation for code artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Recording-consent law is your responsibility; bystanders may not notice the LED in two-party-consent jurisdictions
- Requires Bee hardware purchase; no phone-only free tier verified
- Free Basic history is only 14 days; unlimited memory and integrations need Pro
- Vendor claims are documented claims, not independent tests.
