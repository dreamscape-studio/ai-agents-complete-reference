---
name: fyxer-escalation-sender-protection
description: Protect named escalation senders from ever being filed away, whatever category their mail resembles. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Escalation sender protection — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Protect named escalation senders from ever being filed away, whatever category their mail resembles.

## Inputs

- escalation sender list
- category rules

## Steps

1. Write the skill as a contract: inputs, steps, protected sender list, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

Read-only ask: no approval needed to read the answer, but a human verifies it against the source thread or recording before acting on it.

## Evidence of completion

- The protected sender list exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the protected sender list were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final protected sender list are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Retrieval completeness across old mail and meetings is NOT VERIFIED; absence from an answer is not proof of absence.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
