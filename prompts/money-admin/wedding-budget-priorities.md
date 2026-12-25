# Wedding Budget Priorities

**Category:** Money Admin

## Purpose

Spend a wedding budget where guests feel it.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Allocate wedding budget [BUDGET] for [GUEST_COUNT] guests with priorities [PRIORITIES] and non-negotiables [NON_NEGOTIABLES]. Give category ranges, where couples commonly overspend, questions for suppliers about hidden fees, and a contingency rule. Keep totals adding up with arithmetic shown.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A category budget with overspend warnings.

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
| `[BUDGET]` | money available, with currency |
| `[GUEST_COUNT]` | guest count, with exact names, dates, and numbers where relevant |
| `[PRIORITIES]` | what matters most, in order |
| `[NON_NEGOTIABLES]` | non negotiables, with exact names, dates, and numbers where relevant |

## Expected output

A category budget with overspend warnings.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
