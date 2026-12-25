# Checkout rehearsal, stop before payment

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Copy-ready prompt
```text
Use Handoff to build this cart at [merchant]: [items]. Stop on the payment screen. Report line items, shipping, tax, fees, grand total, delivery estimate, and every pre-ticked box or subscription toggle you found. Do not enter any payment or vault credential.
```

## When to use it
See the true total and dark patterns before committing.

## Before sending
- Replace every bracketed field; delete options that do not apply rather than leaving ambiguity.
- Confirm the budget ceiling, dates with timezone, and stop point match your standing rules.
- If the task involves a first-time merchant, recipient or account, keep the approval gate even if similar tasks were approved before.

## Watch out
Totals can recalculate at payment; ask which figures are provisional.

## After Hark replies
Check the evidence against the source, log cost and outcome in your weekly review, and feed corrections back into memory or standing rules immediately.

[All Hark Pro prompts](README.md) | [Overview](../README.md)
