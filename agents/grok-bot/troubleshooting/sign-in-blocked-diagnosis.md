# Sign-in blocked diagnosis — Grok Bot

[Grok Bot reference](../README.md) | [troubleshooting index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Sign-in blocks on passkey or CAPTCHA; hand to human, redraw boundary.

## Inputs

- site list
- block history

## Steps

1. Stop any automation that is actively making it worse before diagnosing.
2. Compare a working case with the failing one; the diff is usually the answer.
3. Read the agent's stated sources and steps; wrong inputs explain most wrong outputs.
4. Escalate to official support with timestamps and artefacts, not adjectives.
5. Add a guardrail or checklist item so this failure gets caught earlier next time.

## Approval gate

Review each connector or MCP server's scope before authorising, and record who approved it. Shared sign-ins mean one Bot's login is every Bot's login.

## Evidence of completion

- The sign-in diagnosis exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the sign-in diagnosis were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final sign-in diagnosis are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- MCP server trustworthiness depends on the operator; model selection per Bot task is NOT VERIFIED.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
