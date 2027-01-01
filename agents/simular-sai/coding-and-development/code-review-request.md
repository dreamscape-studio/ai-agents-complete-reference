# Simular Sai — Code review request (coding-and-development)

[Simular Sai overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Simular Sai

Simular Sai is hosted computer-use agent / autonomous computer, plus Sai API for developers. This coding-and-development guide is written for that shape and ties directly to your expense receipt filing work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current expense receipt filing setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: vendor benchmark and efficiency figures are vendor-reported, not independently verified here.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Vendor benchmark and efficiency figures are vendor-reported, not independently verified here
- Computer-use agents can act in real accounts: approval gates are essential
- Anything not documented on official pages is NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
