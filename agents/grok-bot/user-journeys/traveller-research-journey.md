# Traveller research journey — Grok Bot

[Grok Bot reference](../README.md) | [user journeys index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

A traveller gets options tables and books personally with receipts kept.

## Inputs

- trip details
- budget cap

## Steps

1. Start from the trigger in the person's day, not from the product's home screen.
2. List what they must prepare, approve, and check, in the order they meet it.
3. Design the unhappy path: missing input, declined consent, failed run, wrong output.
4. Measure the journey in minutes of human attention, not agent runtime.
5. Write the one-paragraph version a new user could follow without help.

## Journey map

| Stage | Person does | Agent does | Gate or risk |
|---|---|---|---|
| Trigger |  |  |  |
| Prepare |  |  | Scope and permissions |
| Delegate |  |  | Instruction quality |
| Decide |  |  | Approval gate |
| File and exit |  |  | Evidence and undo path |

## Approval gate

The subscription owner approves tier changes and top-ups. Bot use draws from a shared weekly usage pool that other Grok activity can consume, so check the pool before long routines.

## Evidence of completion

- The traveller journey map exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the traveller journey map were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final traveller journey map are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- No free or Plus access to Grok Bot; Premium, Super, and Ultra prices are the 2026-12-25 snapshot and tax is excluded.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
