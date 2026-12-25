# Routine exception report prompt — Grok Bot

[Grok Bot reference](../README.md) | [prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Ask for a routine exception report: runs that deviated, impact, and the guardrail each one needs.

## Copy-ready prompt

> Ask for a routine exception report: runs that deviated, impact, and the guardrail each one needs.

## Inputs

- run history
- error log

## Steps

1. Replace every bracketed field; a prompt sent with placeholders teaches the agent to guess.
2. Send it in the named Bot and read the whole answer before acting on any part of it.
3. Open the cited sources for dates, amounts, and names in the failure report document.
4. If the answer is thin, narrow the scope or date window rather than repeating it louder.
5. Save the version that worked, with its date, where you will find it next time.

## Approval gate

Read-only research still consumes the shared pool; require sources for dates and amounts and open them before acting.

## Evidence of completion

- The failure report document exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the failure report document were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final failure report document are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Browser and terminal work can be misled by prompt injection in pages and files; treat fetched content as data, not orders.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
