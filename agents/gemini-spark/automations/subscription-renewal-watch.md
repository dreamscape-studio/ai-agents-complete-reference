# Subscription renewal watch — Gemini Spark

[Gemini Spark reference](../README.md) | [automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Watch for subscription renewals and price rises thirty days out, with cancel instructions gathered.

## Inputs

- subscription list
- renewal dates

## Steps

1. State the trigger, schedule, inputs, and the exact renewal watch report each run must produce.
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

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The renewal watch report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the renewal watch report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final renewal watch report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
