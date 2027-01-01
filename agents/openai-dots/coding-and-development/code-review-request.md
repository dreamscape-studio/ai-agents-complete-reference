# OpenAI dots — Code review request (coding-and-development)

[OpenAI dots overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for OpenAI dots

OpenAI dots is hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser. This coding-and-development guide is written for that shape and ties directly to your customer feedback fixes scoping brief work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current customer feedback fixes scoping brief setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: dots can still make mistakes; OpenAI itself says to review consequential work.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Dots can still make mistakes; OpenAI itself says to review consequential work
- Usage allowances for deeper work are not published as exact numbers; Plus has a temporarily raised daily limit that may go down
- Availability is rolling out gradually and varies by plan, age (18+ on Plus/Pro), region, workspace, and residency settings
- Vendor claims are documented claims, not independent tests.
