# Shorten Without Losing Meaning

**Category:** Writing

## Purpose

Cut a draft to a target length while protecting the essential points.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Shorten the text below to about [TARGET_WORDS] words. Protect these must-keep points: [MUST_KEEP]. Cut repetition, throat-clearing, and weak examples first; never cut a number, name, date, or caveat. Text: [TEXT]

How to work:
1. Restate the audience, purpose, and length limit before drafting.
2. Draft the complete piece, not an outline of it, unless the prompt asks for an outline.
3. Revise once for clarity and once for voice before presenting the final version.

Output format:
The shortened text with its word count, plus a note naming anything important that had to go.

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
| `[MUST_KEEP]` | points that must survive the cut |
| `[TEXT]` | the original draft |

## Expected output

The shortened text with its word count, plus a note naming anything important that had to go.

## Tips and variants

- If it still runs long, ask what to sacrifice: examples, background, or detail.
- Variant: ask for an outline first and approve it before the full draft, or request the same piece in a second tone to compare.
