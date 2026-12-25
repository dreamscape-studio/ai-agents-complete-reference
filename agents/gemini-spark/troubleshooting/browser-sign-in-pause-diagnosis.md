# Browser sign-in pause diagnosis — Gemini Spark

[Gemini Spark reference](../README.md) | [troubleshooting index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Web errands pause for sign-in; choose local or remote browser and credential handling.

## Inputs

- site list
- pause history

## Steps

1. Stop any automation that is actively making it worse before diagnosing.
2. Compare a working case with the failing one; the diff is usually the answer.
3. Read the agent's stated sources and steps; wrong inputs explain most wrong outputs.
4. Escalate to official support with timestamps and artefacts, not adjectives.
5. Add a guardrail or checklist item so this failure gets caught earlier next time.

## Approval gate

Connect apps narrowly, one at a time, and review what each connected app or custom MCP server can read and write. Disconnect anything unused; audit monthly.

## Evidence of completion

- The sign-in pause diagnosis exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the sign-in pause diagnosis were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final sign-in pause diagnosis are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Custom MCP server behaviour depends on the server operator; Google-side sandboxing does not make a third-party server trustworthy.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
