# Slack and Teams answer exposure audit — Fyxer

[Fyxer reference](../README.md) | [security audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Sample chat answers in shared channels and check none exposed client context to the wrong audience.

## Inputs

- channel list
- answer sample

## Steps

1. Freeze changes during the audit or log them, or the chat exposure audit report describes a moving target.
2. Sample real artefacts (shares, approvals, exports) rather than trusting settings pages.
3. Separate configuration risk from product limits; they need different responses.
4. Write findings so a non-specialist owner can act on them without translation.
5. Set the next audit date now, while the findings are still uncomfortable.

## Findings register

| Finding | Blast radius | Owner | Fix by | Verified fixed |
|---|---|---|---|---|
|  |  |  |  | Re-test, not screenshot |
|  |  |  |  |  |
|  |  |  |  |  |

## Approval gate

The Space or thread owner approves the exact recipient list before anything is shared. Viewers sign in free and read-only, but read access to client mail and meeting notes is still disclosure; remove anyone who no longer needs it.

## Evidence of completion

- The chat exposure audit report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the chat exposure audit report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final chat exposure audit report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact Viewer permissions per artefact type are NOT VERIFIED here; test with a non-sensitive Space before sharing client material.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
