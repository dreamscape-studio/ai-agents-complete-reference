# Letta — Refactoring safely (coding-and-development)

[Letta overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Letta

Letta is stateful, self-improving personal-agent harness with persistent memory and identity, proactive schedules and messaging channels, hosted or fully local/self-hosted. This coding-and-development guide is written for that shape and ties directly to your memfs memory versioning work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current memfs memory versioning setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm tests pass before touching structure, and note the baseline.
2. Change structure only; behaviour changes belong in a separate commit.
3. Refactor in small steps, running tests after each one.
4. Stop and revert the step if behaviour shifts unexpectedly.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly).

## Evidence of done

- The refactoring safely artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly)
- Fast-moving product: MemGPT/V1-era tutorials are stale and AgentFile export/import was removed
- Free tier includes no model usage: bring your own API keys or buy credits
- Vendor claims are documented claims, not independent tests.
