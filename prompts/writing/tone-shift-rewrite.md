# Tone Shift Rewrite

**Category:** Writing

## Purpose

Change the tone of a text while keeping its content intact.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Rewrite the text below in a [TARGET_TONE] tone for [AUDIENCE]. Keep all facts, requests, and deadlines identical; change word choice, sentence rhythm, and framing only. If a sentence cannot carry the new tone honestly, flag it instead of forcing it. Text: [TEXT]

How to work:
1. Restate the audience, purpose, and length limit before drafting.
2. Draft the complete piece, not an outline of it, unless the prompt asks for an outline.
3. Revise once for clarity and once for voice before presenting the final version.

Output format:
The rewritten text, with any untranslatable sentences flagged.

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
| `[TARGET_TONE]` | for example firm, warm, or formal |
| `[AUDIENCE]` | who receives it |
| `[TEXT]` | the original text |

## Expected output

The rewritten text, with any untranslatable sentences flagged.

## Tips and variants

- Compare side by side to confirm no commitment quietly changed.
- Variant: ask for an outline first and approve it before the full draft, or request the same piece in a second tone to compare.
