# Credit Card Payoff Schedule

**Category:** Money Admin

## Purpose

Build a card payoff schedule you can stick to.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a payoff schedule for card balance [BALANCE] at rate [RATE] paying [MONTHLY_PAYMENT], assuming no new spending. Show months to clear, total interest estimate with assumptions, effect of adding [EXTRA_AMOUNT], and habits to stop the balance regrowing.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A payoff schedule with interest estimates and habits.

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
| `[BALANCE]` | balance, with exact names, dates, and numbers where relevant |
| `[RATE]` | rate, with exact names, dates, and numbers where relevant |
| `[MONTHLY_PAYMENT]` | monthly payment, with exact names, dates, and numbers where relevant |
| `[EXTRA_AMOUNT]` | extra amount, with exact names, dates, and numbers where relevant |

## Expected output

A payoff schedule with interest estimates and habits.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
