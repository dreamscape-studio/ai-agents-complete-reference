# Financial Paperwork Annual Review

**Category:** Money Admin

## Purpose

Review all money paperwork once a year in one sitting.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan an annual financial review for household [HOUSEHOLD] covering accounts, debts, insurance, will and beneficiaries placeholders, subscriptions, and goals [GOALS]. Sequence the sitting into [SESSION_LENGTH], list documents to gather first, and end with three actions only.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
An annual review agenda with document list.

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
| `[HOUSEHOLD]` | who lives there, ages, and relevant constraints |
| `[GOALS]` | goals, with exact names, dates, and numbers where relevant |
| `[SESSION_LENGTH]` | time available per session |

## Expected output

An annual review agenda with document list.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
