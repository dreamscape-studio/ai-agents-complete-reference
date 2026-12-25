# YouTube research queue — Gemini Spark

[Gemini Spark reference](../README.md) | [integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Queue YouTube videos into a research brief with timestamps and claims to verify, not summaries alone.

## Inputs

- video list
- research question

## Steps

1. List exactly what data crosses this integration, in which direction, and how often.
2. Connect with the narrowest scope offered; prefer read-only until the YouTube research brief proves useful.
3. Run one supervised sync and reconcile the YouTube research brief against the source system record by record.
4. Write down the revocation path and test that disconnecting actually stops the flow.
5. Re-audit scope and membership monthly; integrations widen silently if nobody looks.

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

- The YouTube research brief exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the YouTube research brief were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final YouTube research brief are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Current default model for every plan and region is NOT VERIFIED; the app model menu is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
