# Memory outdated diagnosis — Grok Bot

[Grok Bot reference](../README.md) | [troubleshooting index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Memory serves stale facts; correct entries and audit outputs.

## Inputs

- memory list
- output list

## Steps

1. Stop any automation that is actively making it worse before diagnosing.
2. Compare a working case with the failing one; the diff is usually the answer.
3. Read the agent's stated sources and steps; wrong inputs explain most wrong outputs.
4. Escalate to official support with timestamps and artefacts, not adjectives.
5. Add a guardrail or checklist item so this failure gets caught earlier next time.

## Approval gate

Approve exactly which files, mailboxes, and accounts a Bot may touch. Some sign-in steps still need the human: passkeys, some CAPTCHAs, QR or device approvals, and bank verification.

## Evidence of completion

- The memory diagnosis exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the memory diagnosis were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final memory diagnosis are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Data residency, sub-processors, and training use are NOT VERIFIED here; check current official docs before connecting regulated material.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
