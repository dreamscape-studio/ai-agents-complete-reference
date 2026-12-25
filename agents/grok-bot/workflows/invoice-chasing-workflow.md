# Invoice chasing workflow — Grok Bot

[Grok Bot reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

A Bot tracks overdue invoices and drafts chasers for approval, logging every send.

## Inputs

- invoice register
- chaser tone

## Steps

1. Start from the decision the chaser draft set must support, then work backwards to the minimum inputs.
2. Give the named Bot the bounded task and require sources for every date, amount, and name in the chaser draft set.
3. Inspect the intermediate steps or sources, not only the final chaser draft set.
4. Hand the chaser draft set to its audience only after the approval gate below is satisfied.
5. File the instruction, inputs, and final chaser draft set together so the run is reproducible.

## Approval gate

Approve the exact message and recipient at the approval prompt. Prefer allow-once over allow-always for anything external; review every allow-always grant on a schedule.

## Evidence of completion

- The chaser draft set exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the chaser draft set were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final chaser draft set are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Approval and Auto-review behaviour per action type is documented in general terms; exact coverage of every connector action is NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
