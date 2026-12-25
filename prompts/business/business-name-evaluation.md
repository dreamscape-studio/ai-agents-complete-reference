# Business Name Evaluation

**Category:** Business

## Purpose

Test names for memory, meaning, and availability risks.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Evaluate these business name candidates: [NAMES], for a [BUSINESS_TYPE] serving [CUSTOMERS]. Score each for memorability, pronunciation, spelling after hearing it once, unwanted meanings, domain and trademark risk signals, and room to grow beyond the first offer. Recommend a shortlist and the checks to run before committing.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A scored name evaluation with pre-commitment checks.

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
| `[NAMES]` | candidate names |
| `[BUSINESS_TYPE]` | what the business does |
| `[CUSTOMERS]` | who it serves |

## Expected output

A scored name evaluation with pre-commitment checks.

## Tips and variants

- Say it in a phone greeting; names live or die spoken aloud.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
