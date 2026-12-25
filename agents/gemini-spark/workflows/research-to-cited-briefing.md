# Research to cited briefing — Gemini Spark

[Gemini Spark reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Research a question across Search and Notebook sources and produce a cited briefing document with unknowns labelled.

## Inputs

- research question
- source window
- audience

## Steps

1. Name the owner, the inputs, and who receives the cited briefing document; ambiguous ownership is where this workflow will break.
2. Draft the instruction for a Gemini Task thread with explicit scope, date window, and what to exclude.
3. Compare the first cited briefing document with what a careful human would have produced from the same inputs.
4. Record every correction as an instruction change so the next run inherits it.
5. Set a review date and a kill switch: who can pause it, and how, without asking the agent.

## Approval gate

Read-only proactive checks cannot send, edit, browse, or run third-party apps; still verify dates and amounts against the cited source before acting.

## Evidence of completion

- The cited briefing document exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the cited briefing document were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final cited briefing document are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Current default model for every plan and region is NOT VERIFIED; the app model menu is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
