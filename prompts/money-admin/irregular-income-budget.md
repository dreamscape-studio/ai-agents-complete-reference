# Irregular Income Budget

**Category:** Money Admin

## Purpose

Budget when income changes every month.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a budget for irregular income from [INCOME_TYPE] ranging [INCOME_RANGE] with fixed costs [FIXED_COSTS]. Set a baseline month, a good-month overflow order, a lean-month cut list agreed in advance, and a smoothing buffer target with reasoning.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A baseline budget with overflow and lean-month rules.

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
| `[INCOME_TYPE]` | income type, with exact names, dates, and numbers where relevant |
| `[INCOME_RANGE]` | income range, with exact names, dates, and numbers where relevant |
| `[FIXED_COSTS]` | fixed costs, with exact names, dates, and numbers where relevant |

## Expected output

A baseline budget with overflow and lean-month rules.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
