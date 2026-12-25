# Standup summary routine — Grok Bot

[Grok Bot reference](../README.md) | [automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Daily, summarise standup updates and blockers for the team lead.

## Inputs

- channel
- team list

## Steps

1. Write the automation as a contract: if this trigger, then this standup summary note, never these actions.
2. Test the edge cases first: empty input, duplicate trigger, holiday, and time-zone change.
3. Keep approvals on for any external or irreversible step, however routine it feels.
4. Log each run with inputs, output link, and corrections so drift is visible.
5. Set an expiry or review date; automations outlive the need that created them.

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

The account or Team Bot owner approves membership and audience before sharing. Anything on the shared cloud computer is reachable by every personal Bot on the account.

## Evidence of completion

- The standup summary note exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the standup summary note were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final standup summary note are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Team Bot permission granularity and enterprise admin controls beyond the official docs are NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
