# Tax document gap ask — Fyxer

[Fyxer reference](../README.md) | [prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Ask which clients still owe which documents, grouped by filing deadline, oldest request first.

## Copy-ready prompt

> Ask which clients still owe which documents, grouped by filing deadline, oldest request first.

## Inputs

- document tracker
- deadlines

## Steps

1. Check the scope line first: whose data, what date window, which audience.
2. Ask for the document gap list in the stated structure so gaps are visible, not smoothed over.
3. Challenge one claim at random against its source; if it fails, re-ask with tighter bounds.
4. Keep anything external behind the approval gate below, however good the draft reads.
5. Note the cost or usage of the ask if your plan meters it.

## Approval gate

A named human reads the exact draft, checks names, numbers, dates, and attachments against the source thread, and presses send personally. Fyxer never sends email on your behalf, so any workflow that appears to auto-send is a misconfiguration to stop and fix.

## Evidence of completion

- The document gap list exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the document gap list were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final document gap list are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Draft quality in your tone is a vendor claim, not a guarantee; tone-matching can make a wrong commitment sound confident.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
