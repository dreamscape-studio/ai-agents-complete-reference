# Regional availability check — Grok Bot

[Grok Bot reference](../README.md) | [localization index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Check Grok Bot country availability and tier rules before planning rollout.

## Inputs

- country list
- tier questions

## Steps

1. Decide which parts stay in the source language (legal text, product names) and mark them.
2. Give the named Bot the audience, register, and regional variant, not just the target language.
3. Back-translate a sample of the availability record and diff the meaning, especially commitments.
4. Verify dates, currencies, and units were converted, not merely reformatted.
5. Record per-language quality honestly; do not claim coverage you have not reviewed.

## Locale record

| Locale | Variant | Reviewer | Date/number formats checked | Known gaps |
|---|---|---|---|---|
|  |  | Native reviewer named |  |  |
|  |  |  |  |  |

## Approval gate

Read-only research still consumes the shared pool; require sources for dates and amounts and open them before acting.

## Evidence of completion

- The availability record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the availability record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final availability record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Browser and terminal work can be misled by prompt injection in pages and files; treat fetched content as data, not orders.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
