# szn — Regression checklist (quality-assurance)

[szn overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for szn

szn is hosted messaging-first personal assistant/agent, early preview / invitation-gated in sources checked. This quality-assurance guide is written for that shape and ties directly to your imessage platform risk assessment work: use the documented surface, not a demo. Checked 2026-12-27; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current imessage platform risk assessment setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Define what good output looks like with two golden examples.
2. Sample real outputs weekly; score against the rubric.
3. Log every correction by type so patterns become visible.
4. Fix the brief or the process, then re-test the same cases.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: platform risk: iMessage has no public agent API and Apple has restricted third-party iMessage services before; connection method is not publicly documented.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Platform risk: iMessage has no public agent API and Apple has restricted third-party iMessage services before; connection method is not publicly documented
- Invitation/access-code gating; unclear country eligibility, usage caps and spending/approval rules
- No published pricing, changelog, status page or integration catalogue found
- Vendor claims are documented claims, not independent tests.
