# Genspark — Idempotency checks (reliability-engineering)

[Genspark overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Genspark

Genspark is general-purpose AI workspace / multi-agent productivity platform. This reliability-engineering guide is written for that shape and ties directly to your contract clause summariser work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current contract clause summariser setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Decide what must never fail silently and what may wait until morning.
2. Make retries idempotent so a repeat never double-sends or double-pays.
3. Test backup restore, not just backup creation.
4. Write the incident runbook before the incident, with named owners.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: credit system is complex: task costs vary, flagship models/media use credits, Free Quota is capped weekly, fair-use limits apply.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Credit system is complex: task costs vary, flagship models/media use credits, Free Quota is capped weekly, fair-use limits apply
- Free plan is effectively a capped trial: daily credits end permanently once the lifetime allowance is used
- Plan benefits, model lineups and prices change; in-product pricing is authoritative
- Vendor claims are documented claims, not independent tests.
