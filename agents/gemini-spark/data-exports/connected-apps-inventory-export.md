# Connected apps inventory export — Gemini Spark

[Gemini Spark reference](../README.md) | [data exports index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Export connected apps and MCP servers with scopes and revocation steps.

## Inputs

- app list
- scope details

## Steps

1. List exactly what must come out, in what format, and who will read the apps inventory file afterwards.
2. Export a small slice first and open it without the product to prove it is usable.
3. Check completeness arithmetically: counts, date ranges, and attachments, not spot checks.
4. Store the export outside the product with access limited to named people.
5. Record what does not export; that list is your lock-in, stated honestly.

## Export inventory

| Item | Format | Complete? | Stored at | Owner |
|---|---|---|---|---|
| Primary records |  | Counts reconciled |  |  |
| Attachments and media |  | Sample opened |  |  |
| Metadata (owners, dates, sources) |  |  |  |  |
| Settings, instructions, and automations |  |  |  |  |
| What does not export | n/a | Listed honestly | n/a |  |

## Approval gate

Connect apps narrowly, one at a time, and review what each connected app or custom MCP server can read and write. Disconnect anything unused; audit monthly.

## Evidence of completion

- The apps inventory file exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the apps inventory file were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final apps inventory file are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Custom MCP server behaviour depends on the server operator; Google-side sandboxing does not make a third-party server trustworthy.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
