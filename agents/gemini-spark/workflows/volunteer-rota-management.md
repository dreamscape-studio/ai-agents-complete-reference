# Volunteer rota management — Gemini Spark

[Gemini Spark reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Build and maintain a volunteer rota from availability replies, with reminder drafts and gap alerts.

## Inputs

- volunteer list
- shift pattern

## Steps

1. Name the owner, the inputs, and who receives the volunteer rota sheet; ambiguous ownership is where this workflow will break.
2. Draft the instruction for a Gemini Task thread with explicit scope, date window, and what to exclude.
3. Compare the first volunteer rota sheet with what a careful human would have produced from the same inputs.
4. Record every correction as an instruction change so the next run inherits it.
5. Set a review date and a kill switch: who can pause it, and how, without asking the agent.

## Approval gate

Confirm date, time zone, attendees, and location before the event is created, moved, or cancelled. A schedule will not run while 15 tasks are already running, so check capacity for time-critical work.

## Evidence of completion

- The volunteer rota sheet exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the volunteer rota sheet were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final volunteer rota sheet are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Whether free and paid tiers differ in schedule precision or concurrency is NOT VERIFIED; the 15 running-task cap is documented.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
