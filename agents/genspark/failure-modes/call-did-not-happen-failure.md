# Call did not happen failure — Genspark

[Genspark reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

A scheduled call never happens; check phone setup, credits, and consent before retrying.

## Inputs

- call schedule
- setup status

## Steps

1. Describe the failure precisely: trigger, what the failed call record looked like, and who noticed first.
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

A named human approves the exact message, call script, or text and its recipient list before Super Agent sends or dials. Phone calls and texts need membership, phone setup, and credits; confirm all three first.

## Evidence of completion

- The failed call record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the failed call record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final failed call record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Call and text availability, caller identification, and per-call credit cost by country are NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
