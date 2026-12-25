# Price drop routine — Grok Bot

[Grok Bot reference](../README.md) | [automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Watch prices and alert below ceiling with total cost and seller named.

## Inputs

- product list
- ceilings

## Steps

1. State the trigger, schedule, inputs, and the exact price alert note each run must produce.
2. Dry-run it supervised at least twice, including one run with awkward or missing inputs.
3. Cap the blast radius: audience, spend, and write scope stay narrow until runs are boring.
4. Add a failure alert a human actually reads; silent failure is the default failure.
5. Review run history weekly at first, then monthly, and retire automations nobody reads.

## Automation contract

| Field | Entry |
|---|---|
| Trigger or schedule |  |
| Inputs and scope |  |
| Artefact each run |  |
| Never do |  |
| Failure alert goes to |  |
| Pause method and owner |  |
| Review or expiry date |  |

## Approval gate

The subscription owner approves tier changes and top-ups. Bot use draws from a shared weekly usage pool that other Grok activity can consume, so check the pool before long routines.

## Evidence of completion

- The price alert note exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the price alert note were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final price alert note are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- No free or Plus access to Grok Bot; Premium, Super, and Ultra prices are the 2026-12-25 snapshot and tax is excluded.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
