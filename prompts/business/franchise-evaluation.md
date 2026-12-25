# Franchise Evaluation

**Category:** Business

## Purpose

Evaluate a franchise beyond the sales brochure.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Evaluate buying a [FRANCHISE_TYPE] franchise in [LOCATION]. Investment range: [INVESTMENT]. Analyse total startup and ongoing fees, territory protection, training and support quality, unit economics questions to ask existing owners, exit and resale terms, and red flags in franchise disclosure documents. End with a due-diligence checklist.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A due-diligence evaluation with owner questions and red flags.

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
| `[FRANCHISE_TYPE]` | the franchise category or brand |
| `[LOCATION]` | where it would operate |
| `[INVESTMENT]` | money required |

## Expected output

A due-diligence evaluation with owner questions and red flags.

## Tips and variants

- Talk to owners who left the system, not only those the franchisor offers.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
