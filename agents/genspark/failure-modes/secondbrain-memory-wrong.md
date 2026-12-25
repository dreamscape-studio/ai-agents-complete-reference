# SecondBrain memory wrong — Genspark

[Genspark reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

SecondBrain recalls a wrong fact into a deliverable; correct memory and audit affected outputs.

## Inputs

- memory entry
- deliverable list

## Steps

1. Assume it will happen again and design the recovery path for the memory correction record first.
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

Approve exactly which email, meetings, and files feed SecondBrain and AI Drive. SOC 2 Type II and ISO 27001 are vendor claims in help material; certificates are NOT VERIFIED independently here.

## Evidence of completion

- The memory correction record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the memory correction record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final memory correction record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Sub-processors, model providers receiving your data, and data residency are NOT VERIFIED here; ask before connecting regulated material.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
