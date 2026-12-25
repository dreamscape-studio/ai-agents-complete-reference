# Long job stalls silently — Genspark

[Genspark reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

A long job stalls without checkpoint updates; recover state, cost so far, and restart narrowly.

## Inputs

- job history
- checkpoint log

## Steps

1. Describe the failure precisely: trigger, what the stalled job recovery record looked like, and who noticed first.
2. Reproduce it on a safe case before changing instructions or settings.
3. Separate cause layers: bad input, loose instruction, product limit, or stale connection.
4. Add the guardrail at the cheapest layer that actually prevents recurrence.
5. Write the detection signal so the next occurrence is caught by routine, not luck.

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

Read-only research still burns credits on some models; set the source window and require citations, then open the sources before acting.

## Evidence of completion

- The stalled job recovery record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the stalled job recovery record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final stalled job recovery record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Deep Research and Fact Check output is only as good as its sources; a citation that does not support the claim is a failed check, not a pass.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
