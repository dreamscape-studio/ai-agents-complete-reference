# Motor access Bot control — Grok Bot

[Grok Bot reference](../README.md) | [accessibility index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Control Bots by keyboard, switch, or voice without time-pressured approvals.

## Inputs

- assistive setup
- control surfaces

## Steps

1. Start from the task the person must complete, then find where the accessible control test record blocks it.
2. Prefer native structure (headings, lists, labels, captions) over visual-only formatting.
3. Verify with keyboard-only and screen-reader passes where the surface allows.
4. Keep a plain-text or low-bandwidth fallback for the accessible control test record.
5. Re-test after product updates; accessibility regressions ship silently.

## Access check

| Need | Tested with | Works? | Workaround |
|---|---|---|---|
| Vision (screen reader, magnification) |  |  |  |
| Hearing (captions, transcripts) |  |  |  |
| Motor (keyboard, voice, switch) |  |  |  |
| Cognitive (plain language, pacing) |  |  |  |

## Approval gate

Approve the exact message and recipient at the approval prompt. Prefer allow-once over allow-always for anything external; review every allow-always grant on a schedule.

## Evidence of completion

- The accessible control test record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the accessible control test record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final accessible control test record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Approval and Auto-review behaviour per action type is documented in general terms; exact coverage of every connector action is NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
