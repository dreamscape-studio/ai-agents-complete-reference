# Home maintenance year — Gemini Spark

[Gemini Spark reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Schedule servicing, warranty checks, and seasonal jobs from Drive documents and bill history, with quotes gathered before booking.

## Inputs

- appliance list
- warranty dates
- provider contacts

## Steps

1. Name the owner, the inputs, and who receives the maintenance year plan; ambiguous ownership is where this workflow will break.
2. Draft the instruction for a Gemini Task thread with explicit scope, date window, and what to exclude.
3. Compare the first maintenance year plan with what a careful human would have produced from the same inputs.
4. Record every correction as an instruction change so the next run inherits it.
5. Set a review date and a kill switch: who can pause it, and how, without asking the agent.

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The maintenance year plan exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the maintenance year plan were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final maintenance year plan are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
