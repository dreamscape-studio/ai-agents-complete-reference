# Exit and cancellation pack — Grok Bot

[Grok Bot reference](../README.md) | [data exports index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Assemble exit evidence: exports, revocations, tier cancellation, deletion checks.

## Inputs

- export inventory
- access registers

## Steps

1. Decide the retention rule before exporting: what is kept, where, and for how long.
2. Include metadata (owners, dates, sources) or the exit pack document loses its evidential value.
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

Export or back up files from the cloud computer before deletion, and confirm the exact paths. A Bot with terminal access can remove more than the file you named if the instruction is loose.

## Evidence of completion

- The exit pack document exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the exit pack document were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final exit pack document are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Recovery of deleted cloud-computer files and retention after cancellation are NOT VERIFIED here; keep your own backups.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
