# Payslip Deductions Decoder

**Category:** Money Admin

## Purpose

Understand every line leaving your pay.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Decode this payslip [PAYSLIP_LINES] for worker in [COUNTRY_OR_REGION]. Explain each deduction in plain language, check arithmetic from gross to net, flag lines that look unusual, and list questions for payroll. General explanation, not tax advice.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A line-by-line payslip explanation with checks.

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
| `[PAYSLIP_LINES]` | payslip lines, with exact names, dates, and numbers where relevant |
| `[COUNTRY_OR_REGION]` | your country or region, so rules can be checked locally |

## Expected output

A line-by-line payslip explanation with checks.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
