# Date format safety in bookings — Gemini Spark

[Gemini Spark reference](../README.md) | [localization index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Prevent booking errors from date order and time zone formats across countries.

## Inputs

- locales
- booking types

## Steps

1. Inventory every place language appears: interface, output, notifications, and support replies.
2. Test the date format safety routine with real names, addresses, and holidays from the target locale.
3. Agree how untranslatable or ambiguous terms are flagged instead of guessed.
4. Schedule re-review when source text changes; stale translations mislead politely.
5. Publish the language list you actually support, with limits stated plainly.

## Locale record

| Locale | Variant | Reviewer | Date/number formats checked | Known gaps |
|---|---|---|---|---|
|  |  | Native reviewer named |  |  |
|  |  |  |  |  |

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The date format safety routine exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the date format safety routine were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final date format safety routine are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
