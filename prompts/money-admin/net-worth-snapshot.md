# Net Worth Snapshot

**Category:** Money Admin

## Purpose

Take a clear net worth snapshot without judgement.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a net worth snapshot from assets [ASSETS] and debts [DEBTS] at date [DATE]. Tabulate categories, calculate total with arithmetic shown, note illiquid versus accessible assets, and set a comparison date rather than daily checking. General organisation only.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A net worth table with liquidity notes.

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
| `[ASSETS]` | assets, with exact names, dates, and numbers where relevant |
| `[DEBTS]` | debts, with exact names, dates, and numbers where relevant |
| `[DATE]` | the date, in a clear format |

## Expected output

A net worth table with liquidity notes.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
