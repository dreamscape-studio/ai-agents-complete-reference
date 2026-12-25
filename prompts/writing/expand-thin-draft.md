# Expand a Thin Draft

**Category:** Writing

## Purpose

Add substance to a draft that is too short or too vague.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Expand the draft below to about [TARGET_WORDS] words for [AUDIENCE]. Add evidence, a concrete example, and the strongest counterpoint with a fair answer; do not pad with repetition or generic filler. Mark any fact you are unsure of with [check]. Draft: [TEXT]

How to work:
1. Restate the audience, purpose, and length limit before drafting.
2. Draft the complete piece, not an outline of it, unless the prompt asks for an outline.
3. Revise once for clarity and once for voice before presenting the final version.

Output format:
An expanded draft where every new paragraph adds information, with uncertain facts flagged.

Quality checks before you finish:
- The opening earns the second paragraph and the ending does a job.
- Every claim is either supported, softened, or flagged for checking.
- Length, tone, and format match what was asked for.

Constraints:
- Keep my facts, names, and numbers unchanged unless you flag a suspected error.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[TARGET_WORDS]` | desired final length |
| `[AUDIENCE]` | who will read it |
| `[TEXT]` | the thin draft |

## Expected output

An expanded draft where every new paragraph adds information, with uncertain facts flagged.

## Tips and variants

- Give it your source notes so the expansion uses your material, not invented detail.
- Variant: ask for an outline first and approve it before the full draft, or request the same piece in a second tone to compare.
