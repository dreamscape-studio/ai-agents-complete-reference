# Side business monthly close — Gemini Spark

[Gemini Spark reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Close the month for a side business: receipts to Sheets, invoice drafts, expense summary, and tax folder update.

## Inputs

- receipt folder
- invoice list
- tax folder

## Steps

1. Start from the decision the monthly close pack must support, then work backwards to the minimum inputs.
2. Give a Gemini Task thread the bounded task and require sources for every date, amount, and name in the monthly close pack.
3. Inspect the intermediate steps or sources, not only the final monthly close pack.
4. Hand the monthly close pack to its audience only after the approval gate below is satisfied.
5. File the instruction, inputs, and final monthly close pack together so the run is reproducible.

## Approval gate

Approve exactly which files, photos, or account data leave Google services. Safety checks pause before sharing health, financial, or government-ID information; treat that pause as a stop, not a formality.

## Evidence of completion

- The monthly close pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the monthly close pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final monthly close pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Personal Google Account only for tasks; work and school accounts are not supported for now, and EEA, Nigeria, Switzerland, and the UK are excluded per the help page.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
