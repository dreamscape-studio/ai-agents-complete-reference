# Motor access approval flow — Gemini Spark

[Gemini Spark reference](../README.md) | [accessibility index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Make approval prompts completable by keyboard, switch, or voice without time pressure.

## Inputs

- assistive setup
- prompt examples

## Steps

1. Start from the task the person must complete, then find where the accessible approval test record blocks it.
2. Prefer native structure (headings, lists, labels, captions) over visual-only formatting.
3. Verify with keyboard-only and screen-reader passes where the surface allows.
4. Keep a plain-text or low-bandwidth fallback for the accessible approval test record.
5. Re-test after product updates; accessibility regressions ship silently.

## Access check

| Need | Tested with | Works? | Workaround |
|---|---|---|---|
| Vision (screen reader, magnification) |  |  |  |
| Hearing (captions, transcripts) |  |  |  |
| Motor (keyboard, voice, switch) |  |  |  |
| Cognitive (plain language, pacing) |  |  |  |

## Approval gate

Approve the exact message, recipient, and attachments at the confirmation prompt before anything is sent. Never enter sign-in, payment, or sensitive details directly in the task thread; take over the browser for those fields.

## Evidence of completion

- The accessible approval test record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the accessible approval test record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final accessible approval test record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- The feature is experimental; Google warns mistakes and unintended actions are possible, and prompt injection from email, sites, or documents is a documented risk.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
