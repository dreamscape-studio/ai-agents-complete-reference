# Connector impact prompt — Grok Bot

[Grok Bot reference](../README.md) | [prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Ask what a new connector would expose and what it would enable, before connecting.

## Copy-ready prompt

> Ask what a new connector would expose and what it would enable, before connecting.

## Inputs

- connector details
- data classes

## Steps

1. Adapt the placeholders to your names, dates, and limits; keep the constraints intact.
2. Prefer one bounded ask over a bundle of vague ones when accuracy matters.
3. Require unknowns to be labelled unknown in the impact assessment note, not filled in plausibly.
4. Verify the single most consequential fact independently before acting.
5. File the prompt and answer together if the result will be relied on later.

## Approval gate

Review each connector or MCP server's scope before authorising, and record who approved it. Shared sign-ins mean one Bot's login is every Bot's login.

## Evidence of completion

- The impact assessment note exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the impact assessment note were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final impact assessment note are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- MCP server trustworthiness depends on the operator; model selection per Bot task is NOT VERIFIED.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
