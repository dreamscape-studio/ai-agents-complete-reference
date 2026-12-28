# Delphi — Post incident review (reliability-engineering)

[Delphi overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Delphi

Delphi is hosted Digital Mind: an expert digital twin and public knowledge network reached by chat and voice. This reliability-engineering guide is written for that shape and ties directly to your broadcast campaign planning work: use the documented surface, not a demo. Checked 2026-12-28; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current broadcast campaign planning setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Decide what must never fail silently and what may wait until morning.
2. Make retries idempotent so a repeat never double-sends or double-pays.
3. Test backup restore, not just backup creation.
4. Write the incident runbook before the incident, with named owners.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: primarily an audience-facing representation of a person, not a general task-performing personal assistant.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Primarily an audience-facing representation of a person, not a general task-performing personal assistant
- Own-channel deployment is expensive: the first Premium tier is $5,000/year with no monthly option
- SMS and WhatsApp are restricted to the tailored Immortal tier
- Vendor claims are documented claims, not independent tests.
