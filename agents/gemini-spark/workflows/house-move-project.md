# House move project — Gemini Spark

[Gemini Spark reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Coordinate viewings, mover quotes, utility switches, and address changes with a task list, document folder, and weekly status doc.

## Inputs

- move date
- property details
- provider list

## Steps

1. Start from the decision the house move status document must support, then work backwards to the minimum inputs.
2. Give a Gemini Task thread the bounded task and require sources for every date, amount, and name in the house move status document.
3. Inspect the intermediate steps or sources, not only the final house move status document.
4. Hand the house move status document to its audience only after the approval gate below is satisfied.
5. File the instruction, inputs, and final house move status document together so the run is reproducible.

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The house move status document exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the house move status document were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final house move status document are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
