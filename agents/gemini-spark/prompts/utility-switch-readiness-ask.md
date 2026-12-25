# Utility switch readiness ask — Gemini Spark

[Gemini Spark reference](../README.md) | [prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Ask what is needed to switch a utility provider, with exit fees and dates from bills.

## Copy-ready prompt

> Ask what is needed to switch a utility provider, with exit fees and dates from bills.

## Inputs

- current bill
- tariff offers

## Steps

1. Check the scope line first: whose data, what date window, which audience.
2. Ask for the switch readiness report in the stated structure so gaps are visible, not smoothed over.
3. Challenge one claim at random against its source; if it fails, re-ask with tighter bounds.
4. Keep anything external behind the approval gate below, however good the draft reads.
5. Note the cost or usage of the ask if your plan meters it.

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The switch readiness report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the switch readiness report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final switch readiness report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
