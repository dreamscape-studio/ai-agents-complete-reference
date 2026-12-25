# Premium to Super tier move — Grok Bot

[Grok Bot reference](../README.md) | [migration guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Move tier for pool capacity with usage evidence and team communication.

## Inputs

- usage history
- tier prices

## Steps

1. Inventory what exists today and mark what must move, what can be archived, and what dies.
2. Export from the old home first and verify the export opens without the old tool.
3. Pilot the move on one small, representative slice and reconcile the tier move record record by record.
4. Run old and new in parallel for one full cycle; cut over only on a clean diff.
5. Keep the old export and a rollback note until the new home has survived a month.

## Mapping table

| Old home | New home | Transformation | Verified by |
|---|---|---|---|
| Records and history |  |  | Count reconciliation |
| People and permissions |  | Least-privilege re-grant | Access test |
| Instructions and automations |  | Rewritten, not copied blindly | Supervised run |
| Artefacts and attachments |  | Format checked openable | Sample opened |

## Approval gate

The subscription owner approves tier changes and top-ups. Bot use draws from a shared weekly usage pool that other Grok activity can consume, so check the pool before long routines.

## Evidence of completion

- The tier move record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the tier move record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final tier move record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- No free or Plus access to Grok Bot; Premium, Super, and Ultra prices are the 2026-12-25 snapshot and tax is excluded.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
