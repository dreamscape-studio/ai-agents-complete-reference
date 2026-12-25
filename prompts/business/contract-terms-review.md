# Contract Terms Review (Plain Language)

**Category:** Business

## Purpose

Understand a contract's practical effect before signing.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Explain this contract or term sheet in plain language: [CONTRACT_TEXT]. Cover what each side must do, payment and renewal terms, termination rights, liability and indemnity, intellectual property, and any clause that is unusual or one-sided. List questions to ask the other side. This is general information, not legal advice; flag clauses a lawyer should review. I am the [MY_ROLE] in this agreement.

How to work:
1. State assumptions explicitly and mark which ones need testing before money is spent.
2. Show arithmetic for every financial figure so it can be checked.
3. End with risks, the next concrete step, and who owns it.

Output format:
A plain-language breakdown with flagged clauses and questions to ask.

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
| `[CONTRACT_TEXT]` | the document or relevant clauses |
| `[MY_ROLE]` | buyer, seller, contractor, or client |

## Expected output

A plain-language breakdown with flagged clauses and questions to ask.

## Tips and variants

- Pay special attention to auto-renewal, liability caps, and IP assignment.
- Variant: rerun the same prompt with pessimistic inputs to see whether the plan survives.
