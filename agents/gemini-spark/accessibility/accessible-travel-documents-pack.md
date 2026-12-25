# Accessible travel documents pack — Gemini Spark

[Gemini Spark reference](../README.md) | [accessibility index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Build travel packs with large-print itineraries, step-free route notes, and assistance bookings flagged.

## Inputs

- trip details
- access needs

## Steps

1. Start from the task the person must complete, then find where the accessible travel pack blocks it.
2. Prefer native structure (headings, lists, labels, captions) over visual-only formatting.
3. Verify with keyboard-only and screen-reader passes where the surface allows.
4. Keep a plain-text or low-bandwidth fallback for the accessible travel pack.
5. Re-test after product updates; accessibility regressions ship silently.

## Access check

| Need | Tested with | Works? | Workaround |
|---|---|---|---|
| Vision (screen reader, magnification) |  |  |  |
| Hearing (captions, transcripts) |  |  |  |
| Motor (keyboard, voice, switch) |  |  |  |
| Cognitive (plain language, pacing) |  |  |  |

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The accessible travel pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the accessible travel pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final accessible travel pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
