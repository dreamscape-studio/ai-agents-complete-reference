# Free tier to paid plan decision move — Gemini Spark

[Gemini Spark reference](../README.md) | [migration guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Decide a move from free rollout to a paid tier using compute limits hit, features needed, and region availability.

## Inputs

- usage history
- feature needs

## Steps

1. Inventory what exists today and mark what must move, what can be archived, and what dies.
2. Export from the old home first and verify the export opens without the old tool.
3. Pilot the move on one small, representative slice and reconcile the plan decision memo record by record.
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

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The plan decision memo exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the plan decision memo were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final plan decision memo are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
