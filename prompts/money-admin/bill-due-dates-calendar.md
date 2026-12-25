# Bill Due Dates Calendar

**Category:** Money Admin

## Purpose

See every bill due date in one calendar.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Turn these bills [BILLS] into a due-dates calendar for [HOUSEHOLD], showing amount or estimate, payment method, and account they leave from. Flag clusters that strain one week, annual bills needing monthly set-asides, and reminders to set before each due date.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A bill calendar with clusters and reminder plan.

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
| `[BILLS]` | bills, with exact names, dates, and numbers where relevant |
| `[HOUSEHOLD]` | who lives there, ages, and relevant constraints |

## Expected output

A bill calendar with clusters and reminder plan.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
