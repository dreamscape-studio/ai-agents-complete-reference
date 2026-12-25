# Chat habits to named Bots move — Grok Bot

[Grok Bot reference](../README.md) | [migration guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Convert ad hoc chat delegation into named Bots with scopes and routines.

## Inputs

- task list
- Bot roster

## Steps

1. Decide what history is worth carrying; migrating everything is usually migrating noise.
2. Test the import path with the ugliest real records, not the cleanest.
3. Freeze changes during cutover or keep a change log to replay afterwards.
4. Reconcile totals, dates, and owners in the named Bot migration plan before announcing the move.
5. Document what did not move and why, so nobody rediscovers it as a surprise.

## Mapping table

| Old home | New home | Transformation | Verified by |
|---|---|---|---|
| Records and history |  |  | Count reconciliation |
| People and permissions |  | Least-privilege re-grant | Access test |
| Instructions and automations |  | Rewritten, not copied blindly | Supervised run |
| Artefacts and attachments |  | Format checked openable | Sample opened |

## Approval gate

Read-only research still consumes the shared pool; require sources for dates and amounts and open them before acting.

## Evidence of completion

- The named Bot migration plan exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the named Bot migration plan were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final named Bot migration plan are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Browser and terminal work can be misled by prompt injection in pages and files; treat fetched content as data, not orders.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
