# Bill spike explanation ask — Gemini Spark

[Gemini Spark reference](../README.md) | [prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Ask why a utility bill spiked, citing usage, tariff, and weather factors separately.

## Copy-ready prompt

> Ask why a utility bill spiked, citing usage, tariff, and weather factors separately.

## Inputs

- bill history
- tariff details

## Steps

1. Adapt the placeholders to your names, dates, and limits; keep the constraints intact.
2. Prefer one bounded ask over a bundle of vague ones when accuracy matters.
3. Require unknowns to be labelled unknown in the bill spike explanation, not filled in plausibly.
4. Verify the single most consequential fact independently before acting.
5. File the prompt and answer together if the result will be relied on later.

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The bill spike explanation exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the bill spike explanation were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final bill spike explanation are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
