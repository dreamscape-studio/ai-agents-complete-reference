# szn — Device loss recovery (device-and-platform-use)

[szn overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for szn

szn is hosted messaging-first personal assistant/agent, early preview / invitation-gated in sources checked. This device-and-platform-use guide is written for that shape and ties directly to your monitoring watch design work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current monitoring watch design setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Export agent state before loss, on a schedule.
2. List sessions and tokens to revoke on loss.
3. Test restore onto a spare device or profile.
4. Record recovery steps where family can find them.
5. Apply this with szn to your monitoring watch design work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: platform risk: iMessage has no public agent API and Apple has restricted third-party iMessage services before; connection method is not publicly documented.

## Evidence of done

- The device loss recovery artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Platform risk: iMessage has no public agent API and Apple has restricted third-party iMessage services before; connection method is not publicly documented
- Invitation/access-code gating; unclear country eligibility, usage caps and spending/approval rules
- No published pricing, changelog, status page or integration catalogue found
- Vendor claims are documented claims, not independent tests.
