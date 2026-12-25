# Secondhand Buying Price Check

**Category:** Money Admin

## Purpose

Judge a secondhand price before messaging the seller.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Assess a secondhand [ITEM] listed at [ASKING_PRICE] with condition notes [CONDITION] against comparables I provide [COMPARABLES]. Estimate fair range, questions to ask, checks on collection, and walk-away price with reasoning.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A fair-price assessment with seller questions.

Quality checks before you finish:
- Totals add up and match the figures provided.
- Assumptions, fees, and exclusions are stated, not hidden.
- The next action and its date are unambiguous.

Constraints:
- Do not invent rates, rules, prices, or entitlements; flag them to verify from official sources.
- General information and organisation only; personal financial, tax, or legal advice needs a qualified professional.
- Never ask for passwords, full card numbers, or account credentials.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[ITEM]` | item, with exact names, dates, and numbers where relevant |
| `[ASKING_PRICE]` | asking price, with exact names, dates, and numbers where relevant |
| `[CONDITION]` | condition, with exact names, dates, and numbers where relevant |
| `[COMPARABLES]` | comparables, with exact names, dates, and numbers where relevant |

## Expected output

A fair-price assessment with seller questions.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
