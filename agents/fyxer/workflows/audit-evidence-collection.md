# Audit evidence collection — Fyxer

[Fyxer reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Collect client confirmations and document responses for an audit sample, tracking who was asked, who replied, and what is still missing by deadline.

## Inputs

- audit sample list
- evidence request wording
- deadline

## Steps

1. Name the owner, the inputs, and who receives the evidence collection tracker; ambiguous ownership is where this workflow will break.
2. Draft the instruction for the Fyxer hub, Slack, Teams, or email with explicit scope, date window, and what to exclude.
3. Compare the first evidence collection tracker with what a careful human would have produced from the same inputs.
4. Record every correction as an instruction change so the next run inherits it.
5. Set a review date and a kill switch: who can pause it, and how, without asking the agent.

## Approval gate

A named human reads the exact draft, checks names, numbers, dates, and attachments against the source thread, and presses send personally. Fyxer never sends email on your behalf, so any workflow that appears to auto-send is a misconfiguration to stop and fix.

## Evidence of completion

- The evidence collection tracker exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the evidence collection tracker were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final evidence collection tracker are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Draft quality in your tone is a vendor claim, not a guarantee; tone-matching can make a wrong commitment sound confident.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
