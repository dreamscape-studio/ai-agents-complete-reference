# Workplace Benefits Inventory

**Category:** Money Admin

## Purpose

Use benefits you already pay for or are given.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Inventory workplace benefits from this summary [BENEFITS_SUMMARY] for employee [EMPLOYEE_CONTEXT]. List each benefit, how to claim or activate, deadlines, value if unused, and which to prioritise this quarter. Flag details to confirm with HR.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A benefits inventory with activation steps.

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
| `[BENEFITS_SUMMARY]` | benefits summary, with exact names, dates, and numbers where relevant |
| `[EMPLOYEE_CONTEXT]` | employee context, with exact names, dates, and numbers where relevant |

## Expected output

A benefits inventory with activation steps.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
