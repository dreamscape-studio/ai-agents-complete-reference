# Household Cashflow Map

**Category:** Money Admin

## Purpose

Map money in and out by week, not just by month.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Map household cashflow from income [INCOME_SOURCES_AND_DATES] and outgoings [OUTGOINGS] over [PERIOD]. Show week-by-week pinch points where bills land before pay, suggest moving payment dates or building a buffer, and keep figures exactly as I provide them. General organisation, not financial advice.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A week-by-week cashflow map with pinch points and fixes.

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
| `[INCOME_SOURCES_AND_DATES]` | income sources and dates, with exact names, dates, and numbers where relevant |
| `[OUTGOINGS]` | outgoings, with exact names, dates, and numbers where relevant |
| `[PERIOD]` | the time period covered |

## Expected output

A week-by-week cashflow map with pinch points and fixes.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
