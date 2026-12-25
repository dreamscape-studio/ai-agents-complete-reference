# Calendar briefing Bot workflow — Grok Bot

[Grok Bot reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

A Bot briefs the day from calendar and mail with conflicts and prep notes flagged.

## Inputs

- calendar list
- briefing time

## Steps

1. Start from the decision the daily briefing note must support, then work backwards to the minimum inputs.
2. Give the named Bot the bounded task and require sources for every date, amount, and name in the daily briefing note.
3. Inspect the intermediate steps or sources, not only the final daily briefing note.
4. Hand the daily briefing note to its audience only after the approval gate below is satisfied.
5. File the instruction, inputs, and final daily briefing note together so the run is reproducible.

## Approval gate

A human confirms routine timing, time zone, and stop conditions before a background routine goes live; dry-run it once with approvals on.

## Evidence of completion

- The daily briefing note exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the daily briefing note were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final daily briefing note are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Routine reliability while devices are closed is a vendor claim; missed or duplicated runs must be checked in the routine history.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
