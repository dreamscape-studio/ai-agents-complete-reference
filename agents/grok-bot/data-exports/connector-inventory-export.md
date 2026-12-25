# Connector inventory export — Grok Bot

[Grok Bot reference](../README.md) | [data exports index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Export connectors and MCP servers with scopes and revocation steps.

## Inputs

- connector list
- server list

## Steps

1. Decide the retention rule before exporting: what is kept, where, and for how long.
2. Include metadata (owners, dates, sources) or the connector inventory file loses its evidential value.
3. Verify the export against the live product on a sample of awkward records.
4. Encrypt or access-control the archive; exports concentrate sensitive data.
5. Schedule the next export now; a one-off export is a snapshot, not a safeguard.

## Export inventory

| Item | Format | Complete? | Stored at | Owner |
|---|---|---|---|---|
| Primary records |  | Counts reconciled |  |  |
| Attachments and media |  | Sample opened |  |  |
| Metadata (owners, dates, sources) |  |  |  |  |
| Settings, instructions, and automations |  |  |  |  |
| What does not export | n/a | Listed honestly | n/a |  |

## Approval gate

Review each connector or MCP server's scope before authorising, and record who approved it. Shared sign-ins mean one Bot's login is every Bot's login.

## Evidence of completion

- The connector inventory file exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the connector inventory file were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final connector inventory file are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- MCP server trustworthiness depends on the operator; model selection per Bot task is NOT VERIFIED.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
