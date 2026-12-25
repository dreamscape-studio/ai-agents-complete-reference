# Support drafting team playbook — Grok Bot

[Grok Bot reference](../README.md) | [playbooks index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Run support drafting with grounding, escalation, and quality sampling.

## Inputs

- help docs
- ticket queue

## Steps

1. Start with the smallest audience that still tests the real workflow.
2. Write instructions from observed corrections, not from hopes about the product.
3. Review the support team plan with its audience before expanding to the next group.
4. Budget usage and human review time explicitly for each phase.
5. Document exit criteria before you need them.

## Approval gate

Approve the exact message and recipient at the approval prompt. Prefer allow-once over allow-always for anything external; review every allow-always grant on a schedule.

## Evidence of completion

- The support team plan exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the support team plan were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final support team plan are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Approval and Auto-review behaviour per action type is documented in general terms; exact coverage of every connector action is NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
