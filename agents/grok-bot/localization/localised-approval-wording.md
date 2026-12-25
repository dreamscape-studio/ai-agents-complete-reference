# Localised approval wording — Grok Bot

[Grok Bot reference](../README.md) | [localization index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Word approval prompts clearly in each user's language, including consequences.

## Inputs

- language list
- prompt types

## Steps

1. Decide which parts stay in the source language (legal text, product names) and mark them.
2. Give the named Bot the audience, register, and regional variant, not just the target language.
3. Back-translate a sample of the approval wording pack and diff the meaning, especially commitments.
4. Verify dates, currencies, and units were converted, not merely reformatted.
5. Record per-language quality honestly; do not claim coverage you have not reviewed.

## Locale record

| Locale | Variant | Reviewer | Date/number formats checked | Known gaps |
|---|---|---|---|---|
|  |  | Native reviewer named |  |  |
|  |  |  |  |  |

## Approval gate

Approve the exact message and recipient at the approval prompt. Prefer allow-once over allow-always for anything external; review every allow-always grant on a schedule.

## Evidence of completion

- The approval wording pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the approval wording pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final approval wording pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Approval and Auto-review behaviour per action type is documented in general terms; exact coverage of every connector action is NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
