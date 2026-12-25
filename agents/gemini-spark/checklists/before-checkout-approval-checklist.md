# Before checkout approval checklist — Gemini Spark

[Gemini Spark reference](../README.md) | [checklists index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Checks before approving checkout: merchant, total, delivery, cap, receipt home.

## Inputs

- basket details
- cap settings

## Steps

- [ ] Do the read-only checks first and the state-changing ones last.
- [ ] Where an item says confirm, open the actual screen or document and look.
- [ ] Escalate rather than improvise when an item cannot be completed.
- [ ] Keep the signed list with the checkout checklist so the check is auditable later.
- [ ] Date the checklist version; product changes quietly invalidate old lists.

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The checkout checklist exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the checkout checklist were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final checkout checklist are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
