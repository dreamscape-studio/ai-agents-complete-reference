# Deadline seven-day alert routine — Grok Bot

[Grok Bot reference](../README.md) | [automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Daily, flag deadlines inside seven days with owners and missing inputs.

## Inputs

- deadline register
- owner list

## Steps

1. Start manual: produce the deadline alert note by hand twice so you know what good looks like.
2. Automate only the gathering and drafting; keep judgement and sending human.
3. Run it in parallel with the manual process for one cycle and diff the results.
4. Promote it only when the diff is empty or explained.
5. Name who can pause it and rehearse pausing before you need to.

## Automation contract

| Field | Entry |
|---|---|
| Trigger or schedule |  |
| Inputs and scope |  |
| Artefact each run |  |
| Never do |  |
| Failure alert goes to |  |
| Pause method and owner |  |
| Review or expiry date |  |

## Approval gate

A human confirms routine timing, time zone, and stop conditions before a background routine goes live; dry-run it once with approvals on.

## Evidence of completion

- The deadline alert note exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the deadline alert note were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final deadline alert note are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Routine reliability while devices are closed is a vendor claim; missed or duplicated runs must be checked in the routine history.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
