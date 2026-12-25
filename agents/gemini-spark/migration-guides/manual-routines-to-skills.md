# Manual routines to skills — Gemini Spark

[Gemini Spark reference](../README.md) | [migration guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Convert proven manual prompts into reusable skills with inputs, gates, and examples.

## Inputs

- prompt history
- routine list

## Steps

1. Decide what history is worth carrying; migrating everything is usually migrating noise.
2. Test the import path with the ugliest real records, not the cleanest.
3. Freeze changes during cutover or keep a change log to replay afterwards.
4. Reconcile totals, dates, and owners in the skill conversion pack before announcing the move.
5. Document what did not move and why, so nobody rediscovers it as a surprise.

## Mapping table

| Old home | New home | Transformation | Verified by |
|---|---|---|---|
| Records and history |  |  | Count reconciliation |
| People and permissions |  | Least-privilege re-grant | Access test |
| Instructions and automations |  | Rewritten, not copied blindly | Supervised run |
| Artefacts and attachments |  | Format checked openable | Sample opened |

## Approval gate

Read-only proactive checks cannot send, edit, browse, or run third-party apps; still verify dates and amounts against the cited source before acting.

## Evidence of completion

- The skill conversion pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the skill conversion pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final skill conversion pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Current default model for every plan and region is NOT VERIFIED; the app model menu is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
