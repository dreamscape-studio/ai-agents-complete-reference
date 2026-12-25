# Competitor watch workflow — Grok Bot

[Grok Bot reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

A Bot watches competitor pages and reports only real changes with evidence.

## Inputs

- competitor list
- page list

## Steps

1. Write the trigger, the competitor change report, and the stop condition in one paragraph before opening the named Bot.
2. Run the first pass supervised, with approvals on, on one real but low-risk case.
3. Check the competitor change report against the source material line by line; fix the instruction, not just the output.
4. Only then put it on its normal cadence, and log the first three runs with dates and corrections.
5. Review after two weeks: keep, narrow, or retire based on corrections per run, not on how smooth it felt.

## Approval gate

Read-only research still consumes the shared pool; require sources for dates and amounts and open them before acting.

## Evidence of completion

- The competitor change report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the competitor change report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final competitor change report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Browser and terminal work can be misled by prompt injection in pages and files; treat fetched content as data, not orders.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
