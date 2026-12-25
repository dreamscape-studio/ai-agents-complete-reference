# Bot used wrong file failure — Grok Bot

[Grok Bot reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

A Bot edits or sends the wrong file from the shared computer; contain and rename discipline.

## Inputs

- file inventory
- task history

## Steps

1. Assume it will happen again and design the recovery path for the wrong file incident record first.
2. Check what the agent believed at the time: sources, scope, and approvals it used.
3. Fix the instruction or scope, then re-run the failing case plus two neighbours.
4. Tell affected people what was wrong and what changed; silent fixes erode trust.
5. Log it with date, impact, and fix so patterns across failures become visible.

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

The account or Team Bot owner approves membership and audience before sharing. Anything on the shared cloud computer is reachable by every personal Bot on the account.

## Evidence of completion

- The wrong file incident record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the wrong file incident record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final wrong file incident record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Team Bot permission granularity and enterprise admin controls beyond the official docs are NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
