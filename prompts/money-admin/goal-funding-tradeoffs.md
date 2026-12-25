# Goal Funding Tradeoffs

**Category:** Money Admin

## Purpose

Choose between competing savings goals honestly.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Compare funding goals [GOALS] with monthly capacity [MONTHLY_CAPACITY] and deadlines [DEADLINES]. Show fully funding each in turn versus splitting, what each delay costs, and a recommended order based on my values [VALUES]. General planning, not financial advice.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A goal funding comparison with recommended order.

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
| `[GOALS]` | goals, with exact names, dates, and numbers where relevant |
| `[MONTHLY_CAPACITY]` | monthly capacity, with exact names, dates, and numbers where relevant |
| `[DEADLINES]` | deadlines, with exact names, dates, and numbers where relevant |
| `[VALUES]` | values, with exact names, dates, and numbers where relevant |

## Expected output

A goal funding comparison with recommended order.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
