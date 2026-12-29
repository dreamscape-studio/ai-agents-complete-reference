# szn — Retrieval vs stuffing (context-engineering)

[szn overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for szn

szn is hosted messaging-first personal assistant/agent, early preview / invitation-gated in sources checked. This context-engineering guide is written for that shape and ties directly to your incident response work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current incident response setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Try retrieval first on questions with a findable answer.
2. Stuff only short, stable, always-needed facts.
3. Compare answer quality and cost on the same five questions.
4. Record the rule you chose and why.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: platform risk: iMessage has no public agent API and Apple has restricted third-party iMessage services before; connection method is not publicly documented.

## Evidence of done

- The retrieval vs stuffing artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Platform risk: iMessage has no public agent API and Apple has restricted third-party iMessage services before; connection method is not publicly documented
- Invitation/access-code gating; unclear country eligibility, usage caps and spending/approval rules
- No published pricing, changelog, status page or integration catalogue found
- Vendor claims are documented claims, not independent tests.
