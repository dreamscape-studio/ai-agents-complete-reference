# Deadline register workflow — Grok Bot

[Grok Bot reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

A Bot maintains a deadline register from mail and calendar with owner reminders.

## Inputs

- deadline sources
- owner list

## Steps

1. Name the owner, the inputs, and who receives the deadline register file; ambiguous ownership is where this workflow will break.
2. Draft the instruction for the named Bot with explicit scope, date window, and what to exclude.
3. Compare the first deadline register file with what a careful human would have produced from the same inputs.
4. Record every correction as an instruction change so the next run inherits it.
5. Set a review date and a kill switch: who can pause it, and how, without asking the agent.

## Approval gate

A human confirms routine timing, time zone, and stop conditions before a background routine goes live; dry-run it once with approvals on.

## Evidence of completion

- The deadline register file exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the deadline register file were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final deadline register file are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Routine reliability while devices are closed is a vendor claim; missed or duplicated runs must be checked in the routine history.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
