# Subscription waste ask — Gemini Spark

[Gemini Spark reference](../README.md) | [prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Ask which subscriptions were unused this quarter based on mail and receipts, with renewal dates.

## Copy-ready prompt

> Ask which subscriptions were unused this quarter based on mail and receipts, with renewal dates.

## Inputs

- subscription list
- receipts

## Steps

1. Replace every bracketed field; a prompt sent with placeholders teaches the agent to guess.
2. Send it in a Gemini Task thread and read the whole answer before acting on any part of it.
3. Open the cited sources for dates, amounts, and names in the waste report.
4. If the answer is thin, narrow the scope or date window rather than repeating it louder.
5. Save the version that worked, with its date, where you will find it next time.

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The waste report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the waste report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final waste report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
