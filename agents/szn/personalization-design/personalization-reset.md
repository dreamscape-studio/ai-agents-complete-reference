# szn — Personalization reset (personalization-design)

[szn overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for szn

szn is hosted messaging-first personal assistant/agent, early preview / invitation-gated in sources checked. This personalization-design guide is written for that shape and ties directly to your invite eligibility check work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current invite eligibility check setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Provide one reset that clears inferred preferences.
2. Keep stated preferences unless the user says otherwise.
3. Confirm reset by re-asking a known preference question.
4. Make reset reachable without support tickets.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: platform risk: iMessage has no public agent API and Apple has restricted third-party iMessage services before; connection method is not publicly documented.

## Evidence of done

- The personalization reset artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Platform risk: iMessage has no public agent API and Apple has restricted third-party iMessage services before; connection method is not publicly documented
- Invitation/access-code gating; unclear country eligibility, usage caps and spending/approval rules
- No published pricing, changelog, status page or integration catalogue found
- Vendor claims are documented claims, not independent tests.
