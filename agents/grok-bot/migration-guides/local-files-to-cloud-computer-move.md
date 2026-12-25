# Local files to cloud computer move — Grok Bot

[Grok Bot reference](../README.md) | [migration guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Move working files to the cloud computer with layout, backup, and sensitivity rules.

## Inputs

- file inventory
- folder map

## Steps

1. Inventory what exists today and mark what must move, what can be archived, and what dies.
2. Export from the old home first and verify the export opens without the old tool.
3. Pilot the move on one small, representative slice and reconcile the file migration record record by record.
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

Approve exactly which files, mailboxes, and accounts a Bot may touch. Some sign-in steps still need the human: passkeys, some CAPTCHAs, QR or device approvals, and bank verification.

## Evidence of completion

- The file migration record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the file migration record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final file migration record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Data residency, sub-processors, and training use are NOT VERIFIED here; check current official docs before connecting regulated material.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
