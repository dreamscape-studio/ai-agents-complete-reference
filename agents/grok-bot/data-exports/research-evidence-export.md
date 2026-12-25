# Research evidence export — Grok Bot

[Grok Bot reference](../README.md) | [data exports index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Export claim tables with sources and access dates for audit.

## Inputs

- claim tables
- source list

## Steps

1. Name the purpose (backup, audit, migration, exit) because each needs a different evidence export pack.
2. Test restore or re-import where possible; an untested export is a hope.
3. Document field meanings so the evidence export pack is interpretable in two years.
4. Confirm deletion or retention on the product side after export, per policy.
5. Keep the export log with dates, scope, and who approved each run.

## Export inventory

| Item | Format | Complete? | Stored at | Owner |
|---|---|---|---|---|
| Primary records |  | Counts reconciled |  |  |
| Attachments and media |  | Sample opened |  |  |
| Metadata (owners, dates, sources) |  |  |  |  |
| Settings, instructions, and automations |  |  |  |  |
| What does not export | n/a | Listed honestly | n/a |  |

## Approval gate

Read-only research still consumes the shared pool; require sources for dates and amounts and open them before acting.

## Evidence of completion

- The evidence export pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the evidence export pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final evidence export pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Browser and terminal work can be misled by prompt injection in pages and files; treat fetched content as data, not orders.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
