# Groceries with substitution rules

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Copy-ready prompt
```text
Order this grocery list via Handoff: [list]. Brands must match for [items]; substitutions allowed only within [categories]; never substitute [allergen items]. Basket cap [amount]; ask me before checkout if above it. Report substitutions after delivery.
```

## When to use it
Decide substitutions before the shop.

## Before sending
- Replace every bracketed field; delete options that do not apply rather than leaving ambiguity.
- Confirm the budget ceiling, dates with timezone, and stop point match your standing rules.
- If the task involves a first-time merchant, recipient or account, keep the approval gate even if similar tasks were approved before.

## Watch out
Short-dated items need a rule too.

## After Hark replies
Check the evidence against the source, log cost and outcome in your weekly review, and feed corrections back into memory or standing rules immediately.

[All Hark Pro prompts](README.md) | [Overview](../README.md)
