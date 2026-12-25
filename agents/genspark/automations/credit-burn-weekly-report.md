# Credit burn weekly report — Genspark

[Genspark reference](../README.md) | [automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Report weekly credit burn by tool and job type against the monthly ceiling.

## Inputs

- usage data
- ceiling

## Steps

1. State the trigger, schedule, inputs, and the exact credit burn report each run must produce.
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

Set a credit ceiling for the job before it starts and approve any top-up personally. Task costs vary by model and media; turn off auto-reload until one full billing cycle has been seen.

## Evidence of completion

- The credit burn report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the credit burn report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final credit burn report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Credit costs vary and flagship models and media use credits; Free Quota is capped weekly and fair-use limits apply.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
