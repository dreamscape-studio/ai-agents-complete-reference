# Payment cap blocks checkout — Gemini Spark

[Gemini Spark reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

A legitimate checkout hits the spending cap; verify the basket, then raise the cap deliberately or pay manually.

## Inputs

- basket details
- cap settings

## Steps

1. Assume it will happen again and design the recovery path for the cap blockage record first.
2. Check what the agent believed at the time: sources, scope, and approvals it used.
3. Fix the instruction or scope, then re-run the failing case plus two neighbours.
4. Tell affected people what was wrong and what changed; silent fixes erode trust.
5. Log it with date, impact, and fix so patterns across failures become visible.

## Incident record

| Field | Entry |
|---|---|
| First noticed (date, by whom) |  |
| Trigger and scope |  |
| Who received or acted on faulty output |  |
| Containment taken |  |
| Root cause layer | Input / instruction / product limit / connection |
| Guardrail added |  |
| Added to evaluation set | Yes / no, with case reference |

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The cap blockage record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the cap blockage record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final cap blockage record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
