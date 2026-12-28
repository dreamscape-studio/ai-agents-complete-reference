# Manus — Idempotency checks (reliability-engineering)

[Manus overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Manus

Manus is hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API. This reliability-engineering guide is written for that shape and ties directly to your deliverable acceptance testing work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current deliverable acceptance testing setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Decide what must never fail silently and what may wait until morning.
2. Make retries idempotent so a repeat never double-sends or double-pays.
3. Test backup restore, not just backup creation.
4. Write the incident runbook before the incident, with named owners.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: credit system with no fixed published per-task price; cost predictability is weak.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Credit system with no fixed published per-task price; cost predictability is weak
- Free tier uses a lighter model with low concurrency/automation caps
- 2026 ownership disruption, including a reported data backup/deletion window during the Meta unwind — continuity risk
- Vendor claims are documented claims, not independent tests.
