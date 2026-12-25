# Monday pipeline stale-deal Flow — Fyxer

[Fyxer reference](../README.md) | [automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Every Monday, list deals with no client contact in fourteen days and draft (never send) a check-in for the owner to review.

## Inputs

- stale threshold
- deal owners
- draft tone notes

## Steps

1. State the trigger, schedule, inputs, and the exact stale-deal list with check-in drafts each run must produce.
2. Dry-run it supervised at least twice, including one run with awkward or missing inputs.
3. Cap the blast radius: audience, spend, and write scope stay narrow until runs are boring.
4. Add a failure alert a human actually reads; silent failure is the default failure.
5. Review run history weekly at first, then monthly, and retire automations nobody reads.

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

A named human reads the exact draft, checks names, numbers, dates, and attachments against the source thread, and presses send personally. Fyxer never sends email on your behalf, so any workflow that appears to auto-send is a misconfiguration to stop and fix.

## Evidence of completion

- The stale-deal list with check-in drafts exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the stale-deal list with check-in drafts were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final stale-deal list with check-in drafts are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Draft quality in your tone is a vendor claim, not a guarantee; tone-matching can make a wrong commitment sound confident.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
