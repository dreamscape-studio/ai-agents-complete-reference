# Business Risk Register

**Category:** Business

## Purpose

List risks with owners and mitigations, not worries.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a risk register for [BUSINESS_OR_PROJECT]. Context: [CONTEXT]. For each of the top ten risks: cause, impact if it happens, likelihood, early warning sign, mitigation now, contingency if it hits, and an owner. Rank by expected damage and flag risks that are currently unowned.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A ranked register with warnings, mitigations, contingencies, and owners.

Quality checks before you finish:
- Costs include the owner's time and salary where relevant.
- Recommendations name the condition that would change them.
- Nothing depends on a single optimistic assumption.

Constraints:
- Flag anything needing a qualified professional (legal, tax, accounting) instead of presenting it as settled.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[BUSINESS_OR_PROJECT]` | what is at risk |
| `[CONTEXT]` | stage, market, dependencies |

## Expected output

A ranked register with warnings, mitigations, contingencies, and owners.

## Tips and variants

- A risk without an owner is a worry with formatting.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
