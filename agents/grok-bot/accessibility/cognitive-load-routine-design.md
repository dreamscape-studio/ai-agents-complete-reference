# Cognitive load routine design — Grok Bot

[Grok Bot reference](../README.md) | [accessibility index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Design routines that batch decisions and avoid alert storms.

## Inputs

- routine list
- alert rules

## Steps

1. Name the access need precisely (vision, hearing, motor, cognitive, language) and the low-load routine design it affects.
2. Test with the actual assistive setup the person uses, not a simulation of it.
3. Fix the instruction or format so the low-load routine design arrives accessible by default, not on request.
4. Check the failure path too: error messages, confirmations, and approvals must be reachable.
5. Record what works, what does not, and the workaround, where the next person will find it.

## Access check

| Need | Tested with | Works? | Workaround |
|---|---|---|---|
| Vision (screen reader, magnification) |  |  |  |
| Hearing (captions, transcripts) |  |  |  |
| Motor (keyboard, voice, switch) |  |  |  |
| Cognitive (plain language, pacing) |  |  |  |

## Approval gate

A human confirms routine timing, time zone, and stop conditions before a background routine goes live; dry-run it once with approvals on.

## Evidence of completion

- The low-load routine design exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the low-load routine design were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final low-load routine design are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Routine reliability while devices are closed is a vendor claim; missed or duplicated runs must be checked in the routine history.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
