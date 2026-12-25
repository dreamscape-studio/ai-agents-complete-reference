# Unanswered VIP escalation Flow — Fyxer

[Fyxer reference](../README.md) | [automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Alert the owner when mail from named VIP senders sits unanswered beyond four business hours, with subject and wait time.

## Inputs

- VIP sender list
- wait threshold
- alert channel

## Steps

1. Start manual: produce the VIP escalation alerts by hand twice so you know what good looks like.
2. Automate only the gathering and drafting; keep judgement and sending human.
3. Run it in parallel with the manual process for one cycle and diff the results.
4. Promote it only when the diff is empty or explained.
5. Name who can pause it and rehearse pausing before you need to.

## Automation contract

| Field | Entry |
|---|---|
| Trigger or schedule |  |
| Inputs and scope |  |
| Artefact each run |  |
| Never do |  |
| Failure alert goes to |  |
| Pause method and owner |  |
| Review or expiry date |  |

## Approval gate

Read-only ask: no approval needed to read the answer, but a human verifies it against the source thread or recording before acting on it.

## Evidence of completion

- The VIP escalation alerts exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the VIP escalation alerts were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final VIP escalation alerts are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Retrieval completeness across old mail and meetings is NOT VERIFIED; absence from an answer is not proof of absence.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
