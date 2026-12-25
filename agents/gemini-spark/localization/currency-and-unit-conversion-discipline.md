# Currency and unit conversion discipline — Gemini Spark

[Gemini Spark reference](../README.md) | [localization index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Convert currencies and units explicitly in shopping, travel, and bill tasks, showing both figures.

## Inputs

- currencies
- unit systems

## Steps

1. Fix the locale list, date and number formats, and who reviews each language natively.
2. Separate translatable text from names, amounts, and dates that must never be altered.
3. Pilot the conversion discipline note in one language with a native reviewer scoring tone, not just accuracy.
4. Check layout fallout: text expansion, right-to-left rendering, and sorting.
5. Keep a glossary of approved terms so the next conversion discipline note does not reinvent them.

## Locale record

| Locale | Variant | Reviewer | Date/number formats checked | Known gaps |
|---|---|---|---|---|
|  |  | Native reviewer named |  |  |
|  |  |  |  |  |

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The conversion discipline note exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the conversion discipline note were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final conversion discipline note are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
