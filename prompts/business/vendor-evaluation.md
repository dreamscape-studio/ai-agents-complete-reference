# Vendor Evaluation

**Category:** Business

## Purpose

Choose a vendor on criteria set before the sales calls.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a vendor evaluation for [NEED] with candidates [CANDIDATES]. Define weighted criteria (fit, total cost over [PERIOD], support, security, exit costs, references), score each candidate with evidence, list questions to ask before signing, and flag contract terms to negotiate. Recommend one and state the condition that would flip it.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A weighted scorecard with evidence, questions, and a conditional recommendation.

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
| `[NEED]` | what you are buying |
| `[CANDIDATES]` | vendors under consideration |
| `[PERIOD]` | contract horizon for total cost |

## Expected output

A weighted scorecard with evidence, questions, and a conditional recommendation.

## Tips and variants

- Total cost includes migration, training, and leaving; price is only the entry fee.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
