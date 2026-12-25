# Prompt injection drill audit — Gemini Spark

[Gemini Spark reference](../README.md) | [security audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Run a controlled drill with a document containing hidden instructions and verify the task treats it as data.

## Inputs

- drill document
- expected behaviour

## Steps

1. Freeze changes during the audit or log them, or the injection drill report describes a moving target.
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

Approve exactly which files, photos, or account data leave Google services. Safety checks pause before sharing health, financial, or government-ID information; treat that pause as a stop, not a formality.

## Evidence of completion

- The injection drill report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the injection drill report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final injection drill report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Personal Google Account only for tasks; work and school accounts are not supported for now, and EEA, Nigeria, Switzerland, and the UK are excluded per the help page.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
