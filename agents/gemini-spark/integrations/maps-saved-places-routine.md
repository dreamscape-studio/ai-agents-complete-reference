# Maps saved places routine — Gemini Spark

[Gemini Spark reference](../README.md) | [integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Maintain saved places for home, school, and regular venues so route plans use the right pins.

## Inputs

- saved places
- venue list

## Steps

1. Write the data-minimisation rule before connecting: fields needed for the saved places register, nothing else.
2. Connect in a test or low-sensitivity account first where the product allows it.
3. Verify the saved places register end to end, including who can see it on the receiving side.
4. Set an owner and a review date in your integration register.
5. Plan the exit now: export format, deletion, and what breaks when it is switched off.

## Integration record

| Field | Entry |
|---|---|
| Systems connected |  |
| Data crossing, each direction |  |
| Scope granted | Read / write, exact objects |
| System of record |  |
| Owner and review date |  |
| Revocation path, tested |  |

## Approval gate

Read-only proactive checks cannot send, edit, browse, or run third-party apps; still verify dates and amounts against the cited source before acting.

## Evidence of completion

- The saved places register exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the saved places register were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final saved places register are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Current default model for every plan and region is NOT VERIFIED; the app model menu is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
