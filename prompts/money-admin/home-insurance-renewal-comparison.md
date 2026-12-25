# Home Insurance Renewal Comparison

**Category:** Money Admin

## Purpose

Compare home insurance renewals like for like.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Compare home insurance quotes [QUOTES] for property [PROPERTY]. Align cover limits, excesses, exclusions, and optional extras in a table, flag where cheaper means thinner cover, and list questions for insurers. General comparison, not insurance advice.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A like-for-like insurance comparison table.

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
| `[QUOTES]` | quotes, with exact names, dates, and numbers where relevant |
| `[PROPERTY]` | property, with exact names, dates, and numbers where relevant |

## Expected output

A like-for-like insurance comparison table.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
