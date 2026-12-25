# Bill due date guard schedule — Gemini Spark

[Gemini Spark reference](../README.md) | [automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Watch Gmail for bills and remind three days before due dates with amount and account named.

## Inputs

- bill senders
- reminder lead time

## Steps

1. Start manual: produce the bill due reminders by hand twice so you know what good looks like.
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

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The bill due reminders exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the bill due reminders were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final bill due reminders are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
