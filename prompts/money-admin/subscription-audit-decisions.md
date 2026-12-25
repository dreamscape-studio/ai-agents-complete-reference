# Subscription Audit Decisions

**Category:** Money Admin

## Purpose

Decide each subscription on use, not guilt.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Audit subscriptions [SUBSCRIPTIONS] with costs and last-used notes. For each recommend keep, downgrade, pause, or cancel with reasoning, total monthly and yearly savings, and cancellation steps or renewal traps to check. Respect services I mark as essential: [ESSENTIALS].

How to work:
1. Restate the figures provided and the decision they support before calculating.
2. Show arithmetic and assumptions so every total can be checked.
3. End with next actions, dates, and anything to verify with a qualified professional.

Output format:
A keep-or-cancel table with savings totals.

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
| `[SUBSCRIPTIONS]` | subscriptions, with exact names, dates, and numbers where relevant |
| `[ESSENTIALS]` | essentials, with exact names, dates, and numbers where relevant |

## Expected output

A keep-or-cancel table with savings totals.

## Tips and variants

- Use real figures from statements, rounded if you prefer, rather than guesses.
- Variant: ask what changes if income drops or a bill rises by a stated amount.
