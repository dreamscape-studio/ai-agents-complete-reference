# OpenAI dots — Test writing workflow (coding-and-development)

[OpenAI dots overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for OpenAI dots

OpenAI dots is hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser. This coding-and-development guide is written for that shape and ties directly to your data quality sweep skill work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current data quality sweep skill setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the failing test that proves the bug or missing behaviour first.
2. Cover the happy path, one boundary case and one failure case.
3. Run the full relevant suite, not only the new test.
4. Delete or fix flaky tests; a suite nobody trusts protects nothing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: dots can still make mistakes; OpenAI itself says to review consequential work.

## Evidence of done

- The test writing workflow artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Dots can still make mistakes; OpenAI itself says to review consequential work
- Usage allowances for deeper work are not published as exact numbers; Plus has a temporarily raised daily limit that may go down
- Availability is rolling out gradually and varies by plan, age (18+ on Plus/Pro), region, workspace, and residency settings
- Vendor claims are documented claims, not independent tests.
