# Finance invoice journey — Grok Bot

[Grok Bot reference](../README.md) | [user journeys index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

A finance owner chases invoices with drafted messages and logged sends.

## Inputs

- invoice register
- tone rules

## Steps

1. Name the person, their starting point, and the outcome they would call success.
2. Walk the journey step by step, marking where the named Bot acts, where the human decides, and where it waits.
3. Note every handoff and what context must survive it for the finance journey map to stay correct.
4. Identify the moment of highest risk (send, share, spend, delete) and put the gate there.
5. End with the artefact the person keeps and how they would undo or exit.

## Journey map

| Stage | Person does | Agent does | Gate or risk |
|---|---|---|---|
| Trigger |  |  |  |
| Prepare |  |  | Scope and permissions |
| Delegate |  |  | Instruction quality |
| Decide |  |  | Approval gate |
| File and exit |  |  | Evidence and undo path |

## Approval gate

Approve the exact message and recipient at the approval prompt. Prefer allow-once over allow-always for anything external; review every allow-always grant on a schedule.

## Evidence of completion

- The finance journey map exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the finance journey map were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final finance journey map are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Approval and Auto-review behaviour per action type is documented in general terms; exact coverage of every connector action is NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
