# Approval hardening playbook — Grok Bot

[Grok Bot reference](../README.md) | [playbooks index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Harden approvals: matrix by risk, allow-always reviews, prompt clarity.

## Inputs

- action types
- grant list

## Steps

1. Set the goal, owner, and the date by which this playbook must prove itself.
2. Run phase one supervised with approvals on; widen scope only on evidence.
3. Track the approval hardening plan and correction rate weekly so progress is arithmetic.
4. Hold the approval gates even under deadline pressure; that is when they matter.
5. Close with a retrospective: keep, narrow, or retire each part, with reasons.

## Approval gate

Approve the exact message and recipient at the approval prompt. Prefer allow-once over allow-always for anything external; review every allow-always grant on a schedule.

## Evidence of completion

- The approval hardening plan exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the approval hardening plan were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final approval hardening plan are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Approval and Auto-review behaviour per action type is documented in general terms; exact coverage of every connector action is NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
