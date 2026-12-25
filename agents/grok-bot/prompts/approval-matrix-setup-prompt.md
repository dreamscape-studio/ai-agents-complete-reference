# Approval matrix setup prompt — Grok Bot

[Grok Bot reference](../README.md) | [prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Ask to draft an approval matrix by action type and risk for owner approval.

## Copy-ready prompt

> Ask to draft an approval matrix by action type and risk for owner approval.

## Inputs

- action types
- risk appetite

## Steps

1. Check the scope line first: whose data, what date window, which audience.
2. Ask for the approval matrix draft in the stated structure so gaps are visible, not smoothed over.
3. Challenge one claim at random against its source; if it fails, re-ask with tighter bounds.
4. Keep anything external behind the approval gate below, however good the draft reads.
5. Note the cost or usage of the ask if your plan meters it.

## Approval gate

Approve the exact message and recipient at the approval prompt. Prefer allow-once over allow-always for anything external; review every allow-always grant on a schedule.

## Evidence of completion

- The approval matrix draft exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the approval matrix draft were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final approval matrix draft are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Approval and Auto-review behaviour per action type is documented in general terms; exact coverage of every connector action is NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
