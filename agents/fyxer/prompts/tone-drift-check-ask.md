# Tone drift check ask — Fyxer

[Fyxer reference](../README.md) | [prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Ask where recent drafts drift from three example sent emails in formality, length, and sign-off.

## Copy-ready prompt

> Ask where recent drafts drift from three example sent emails in formality, length, and sign-off.

## Inputs

- example emails
- draft sample

## Steps

1. Adapt the placeholders to your names, dates, and limits; keep the constraints intact.
2. Prefer one bounded ask over a bundle of vague ones when accuracy matters.
3. Require unknowns to be labelled unknown in the tone drift report, not filled in plausibly.
4. Verify the single most consequential fact independently before acting.
5. File the prompt and answer together if the result will be relied on later.

## Approval gate

A named human reads the exact draft, checks names, numbers, dates, and attachments against the source thread, and presses send personally. Fyxer never sends email on your behalf, so any workflow that appears to auto-send is a misconfiguration to stop and fix.

## Evidence of completion

- The tone drift report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the tone drift report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final tone drift report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Draft quality in your tone is a vendor claim, not a guarantee; tone-matching can make a wrong commitment sound confident.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
