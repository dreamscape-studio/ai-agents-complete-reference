# Expenses Claim Evidence

**Category:** Money Admin

## Purpose

Submit an expenses claim that is approved first time.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Prepare an expenses claim for [TRIP_OR_PURPOSE] from receipts [RECEIPTS] under policy points I provide [POLICY_POINTS]. Tabulate date, item, amount, category, and evidence attached, flag items likely to be queried, and draft the covering note.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A tabulated claim with queried-item flags and covering note.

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
| `[TRIP_OR_PURPOSE]` | trip or purpose, with exact names, dates, and numbers where relevant |
| `[RECEIPTS]` | receipts, with exact names, dates, and numbers where relevant |
| `[POLICY_POINTS]` | policy points, with exact names, dates, and numbers where relevant |

## Expected output

A tabulated claim with queried-item flags and covering note.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
