# Teams meeting Bot scope — Grok Bot

[Grok Bot reference](../README.md) | [integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Scope Teams meeting joining, notes, and distribution with consent rules.

## Inputs

- meeting types
- consent text

## Steps

1. Write the data-minimisation rule before connecting: fields needed for the Teams Bot scope record, nothing else.
2. Connect in a test or low-sensitivity account first where the product allows it.
3. Verify the Teams Bot scope record end to end, including who can see it on the receiving side.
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

Confirm consent before a Bot joins, records, or transcribes a meeting, and agree where notes are stored and who can read them.

## Evidence of completion

- The Teams Bot scope record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the Teams Bot scope record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final Teams Bot scope record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Transcription accuracy and meeting-platform coverage are NOT VERIFIED here; verify names, numbers, and commitments.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
