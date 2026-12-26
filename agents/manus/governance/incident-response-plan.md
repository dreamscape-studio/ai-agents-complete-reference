# Manus — Incident response plan

[Manus overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Manus

Manus is hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and api. This governanc guide is written for that shape,
and it ties directly to your automation scheduling design work: measure and govern the real
workflow, not a demo. Added in v14.0.0 (2026-12-26); unconfirmed product
claims are marked NOT VERIFIED.

## Inputs

- Your current automation scheduling design setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the baseline down: how this works today, with numbers where you
   have them and NOT VERIFIED where you do not.
2. Change one variable at a time; keep the approval gate before any
   external effect, spend or deletion.
3. Run it on real work for a week; log completions, corrections, cost
   and anything that surprised you.
4. Compare against the baseline honestly. Keep, adjust or drop based on
   evidence, not enthusiasm.
5. Record the decision and the date so the next review starts from facts.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits
for your explicit yes. Specific caution: credit system with no fixed published per-task price; cost predictability is weak.

## Evidence of done

- The log or scorecard itself, dated, with the numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Free tier uses a lighter model with low concurrency/automation caps
- Vendor claims are documented claims, not independent tests.
