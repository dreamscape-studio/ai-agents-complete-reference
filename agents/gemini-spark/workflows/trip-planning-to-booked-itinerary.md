# Trip planning to booked itinerary — Gemini Spark

[Gemini Spark reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Plan a trip from Gmail confirmations, Calendar holds, Maps routes, and Flights and Hotels search, booking only after price and traveller approval.

## Inputs

- dates and travellers
- budget cap
- confirmation emails

## Steps

1. Write the trigger, the booked itinerary file, and the stop condition in one paragraph before opening a Gemini Task thread.
2. Run the first pass supervised, with approvals on, on one real but low-risk case.
3. Check the booked itinerary file against the source material line by line; fix the instruction, not just the output.
4. Only then put it on its normal cadence, and log the first three runs with dates and corrections.
5. Review after two weeks: keep, narrow, or retire based on corrections per run, not on how smooth it felt.

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The booked itinerary file exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the booked itinerary file were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final booked itinerary file are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
