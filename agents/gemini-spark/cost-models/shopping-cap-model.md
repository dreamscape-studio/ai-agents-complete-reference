# Shopping cap model — Gemini Spark

[Gemini Spark reference](../README.md) | [cost models index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Set per-task and monthly Google Pay caps from typical basket sizes and error tolerance.

## Inputs

- basket history
- cap options

## Steps

1. State what the shopping cap model must save or earn to break even, in hours or revenue.
2. Count top-ups, overages, and the purchases the agent makes for you, not only the plan fee.
3. Stress-test the model at double volume and at the next tier up.
4. Decide who can authorise spend increases and how they are notified.
5. Keep receipts and usage exports outside the product so the model survives exit.

## Model skeleton

| Line | Your figure | Source |
|---|---|---|
| Subscription (seats x tier price) |  | Dated pricing snapshot, confirmed in-product |
| Variable usage at normal volume |  | Usage export or credit table |
| Variable usage at peak volume |  | Peak-month estimate, stated as such |
| Human review time (hours x rate) |  | Timed sample, not a guess |
| Top-ups and agent-made purchases |  | Receipts kept outside the product |
| Total cost per artefact |  | Total divided by artefacts produced |

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The shopping cap model exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the shopping cap model were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final shopping cap model are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
