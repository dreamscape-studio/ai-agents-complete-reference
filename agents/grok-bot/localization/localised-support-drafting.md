# Localised support drafting — Grok Bot

[Grok Bot reference](../README.md) | [localization index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Draft support replies in the customer's language and register with grounded answers.

## Inputs

- language list
- help docs

## Steps

1. Fix the locale list, date and number formats, and who reviews each language natively.
2. Separate translatable text from names, amounts, and dates that must never be altered.
3. Pilot the localised draft queue in one language with a native reviewer scoring tone, not just accuracy.
4. Check layout fallout: text expansion, right-to-left rendering, and sorting.
5. Keep a glossary of approved terms so the next localised draft queue does not reinvent them.

## Locale record

| Locale | Variant | Reviewer | Date/number formats checked | Known gaps |
|---|---|---|---|---|
|  |  | Native reviewer named |  |  |
|  |  |  |  |  |

## Approval gate

Approve the exact message and recipient at the approval prompt. Prefer allow-once over allow-always for anything external; review every allow-always grant on a schedule.

## Evidence of completion

- The localised draft queue exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the localised draft queue were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final localised draft queue are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Approval and Auto-review behaviour per action type is documented in general terms; exact coverage of every connector action is NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
