# Home manager bill journey — Gemini Spark

[Gemini Spark reference](../README.md) | [user journeys index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

A home manager audits bills, compares tariffs, and approves switches with caps set.

## Inputs

- bill history
- tariffs

## Steps

1. Start from the trigger in the person's day, not from the product's home screen.
2. List what they must prepare, approve, and check, in the order they meet it.
3. Design the unhappy path: missing input, declined consent, failed run, wrong output.
4. Measure the journey in minutes of human attention, not agent runtime.
5. Write the one-paragraph version a new user could follow without help.

## Journey map

| Stage | Person does | Agent does | Gate or risk |
|---|---|---|---|
| Trigger |  |  |  |
| Prepare |  |  | Scope and permissions |
| Delegate |  |  | Instruction quality |
| Decide |  |  | Approval gate |
| File and exit |  |  | Evidence and undo path |

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The home manager journey map exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the home manager journey map were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final home manager journey map are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
