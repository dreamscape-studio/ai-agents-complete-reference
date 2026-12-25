# Pension Contribution Questions

**Category:** Money Admin

## Purpose

Prepare pension questions for an employer or adviser.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Prepare pension questions for situation [SITUATION] with current arrangement [CURRENT_PENSION]. Cover employer matching, charges, investment choices in general terms, tax relief questions to verify, and retirement age flexibility. General preparation, not pension advice.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A question list for employer or adviser.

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
| `[SITUATION]` | situation, with exact names, dates, and numbers where relevant |
| `[CURRENT_PENSION]` | current pension, with exact names, dates, and numbers where relevant |

## Expected output

A question list for employer or adviser.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
