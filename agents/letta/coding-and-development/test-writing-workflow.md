# Letta — Test writing workflow (coding-and-development)

[Letta overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Letta

Letta is stateful, self-improving personal-agent harness with persistent memory and identity, proactive schedules and messaging channels, hosted or fully local/self-hosted. This coding-and-development guide is written for that shape and ties directly to your local only privacy mode work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current local only privacy mode setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the failing test that proves the bug or missing behaviour first.
2. Cover the happy path, one boundary case and one failure case.
3. Run the full relevant suite, not only the new test.
4. Delete or fix flaky tests; a suite nobody trusts protects nothing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly).

## Evidence of done

- The test writing workflow artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly)
- Fast-moving product: MemGPT/V1-era tutorials are stale and AgentFile export/import was removed
- Free tier includes no model usage: bring your own API keys or buy credits
- Vendor claims are documented claims, not independent tests.
