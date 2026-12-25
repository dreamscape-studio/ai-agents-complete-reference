# Student Loan Repayment Explainer

**Category:** Money Admin

## Purpose

Understand student loan repayment mechanics generally.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Explain student loan repayment for plan type [PLAN_TYPE] in [COUNTRY_OR_REGION] with income scenario [INCOME_SCENARIO]. Cover threshold mechanics, interest in general terms, when repayments stop, and overpaying considerations, flagging rules to verify from official sources. General information only.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A plain-language repayment explainer with verify flags.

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
| `[PLAN_TYPE]` | plan type, with exact names, dates, and numbers where relevant |
| `[COUNTRY_OR_REGION]` | your country or region, so rules can be checked locally |
| `[INCOME_SCENARIO]` | income scenario, with exact names, dates, and numbers where relevant |

## Expected output

A plain-language repayment explainer with verify flags.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
