# Photo archive to album — Gemini Spark

[Gemini Spark reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Sort Google Photos from an event into an album, draft captions, and share only with named family members.

## Inputs

- event date
- photo set
- share list

## Steps

1. Start from the decision the shared event album must support, then work backwards to the minimum inputs.
2. Give a Gemini Task thread the bounded task and require sources for every date, amount, and name in the shared event album.
3. Inspect the intermediate steps or sources, not only the final shared event album.
4. Hand the shared event album to its audience only after the approval gate below is satisfied.
5. File the instruction, inputs, and final shared event album together so the run is reproducible.

## Approval gate

Confirm the exact people and permission level before sharing. Editing shared Docs, Sheets, or Slides requires reviewing and confirming the planned edits first.

## Evidence of completion

- The shared event album exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the shared event album were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final shared event album are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Per-app third-party availability by region is NOT VERIFIED here; the November 2026 figure of more than 60 connected apps is a vendor claim.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
