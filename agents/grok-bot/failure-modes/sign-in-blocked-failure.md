# Sign-in blocked failure — Grok Bot

[Grok Bot reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

A Bot hits passkey, CAPTCHA, or bank verification; hand to human and redraw boundaries.

## Inputs

- site list
- block history

## Steps

1. Describe the failure precisely: trigger, what the sign-in block record looked like, and who noticed first.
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

Review each connector or MCP server's scope before authorising, and record who approved it. Shared sign-ins mean one Bot's login is every Bot's login.

## Evidence of completion

- The sign-in block record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the sign-in block record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final sign-in block record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- MCP server trustworthiness depends on the operator; model selection per Bot task is NOT VERIFIED.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
