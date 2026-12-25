# Notetaker joins sensitive meeting — Fyxer

[Fyxer reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

The notetaker appears in a meeting that should never be recorded; remove it, delete artefacts, and narrow join scope.

## Inputs

- meeting details
- join scope setting

## Steps

1. Map the blast radius: who received, paid, or acted on the faulty notetaker incident record.
2. Contain first (pause, revoke, correct), investigate second.
3. Look for siblings: the same loose instruction usually fails in more than one place.
4. Decide whether the fix is a narrower scope, a stronger gate, or retiring the task.
5. Add this case to your evaluation set so regressions are caught by test, not by users.

## Incident record

| Field | Entry |
|---|---|
| First noticed (date, by whom) |  |
| Trigger and scope |  |
| Who received or acted on faulty output |  |
| Containment taken |  |
| Root cause layer | Input / instruction / product limit / connection |
| Guardrail added |  |
| Added to evaluation set | Yes / no, with case reference |

## Approval gate

The meeting host confirms participant notification and consent wording before the notetaker joins, and honours any decline or removal request immediately. Recording-consent law varies by place and sector and remains your obligation.

## Evidence of completion

- The notetaker incident record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the notetaker incident record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final notetaker incident record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact retention for recordings and transcripts is NOT VERIFIED; some marketing pages describe email-content storage differently from the help centre, which states 12-month copies.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
