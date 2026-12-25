# Warranty Versus Repair Decision

**Category:** Money Admin

## Purpose

Decide repair, warranty claim, or replace with clear maths.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Decide next steps for broken [ITEM] aged [AGE] with warranty status [WARRANTY], repair quote [REPAIR_QUOTE], and replacement cost [REPLACEMENT_COST]. Weigh cost, remaining life, downtime, consumer rights questions to verify locally, and environmental impact.

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A repair-versus-replace decision with reasoning.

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
| `[ITEM]` | item, with exact names, dates, and numbers where relevant |
| `[AGE]` | age, with exact names, dates, and numbers where relevant |
| `[WARRANTY]` | warranty, with exact names, dates, and numbers where relevant |
| `[REPAIR_QUOTE]` | repair quote, with exact names, dates, and numbers where relevant |
| `[REPLACEMENT_COST]` | replacement cost, with exact names, dates, and numbers where relevant |

## Expected output

A repair-versus-replace decision with reasoning.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
