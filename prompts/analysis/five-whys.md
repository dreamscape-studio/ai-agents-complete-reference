# Five Whys With Evidence Checks

**Category:** Analysis

## Purpose

Use five whys without sliding into speculation.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Apply the five whys to [PROBLEM] in [CONTEXT]. At each why, state the answer, the evidence for it, and an alternative branch worth checking. Stop when you reach a cause you can act on, whether that is three whys or seven. End with countermeasures matched to the deepest verified cause.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A verified why-chain with countermeasures.

Quality checks before you finish:
- Evidence quality is weighed, not merely counted.
- Absolute and relative figures are not confused.
- The recommendation states its own fragility and next evidence to gather.

Constraints:
- Distinguish correlation from causation and flag where data cannot settle the question.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[PROBLEM]` | the issue |
| `[CONTEXT]` | where it happened |

## Expected output

A verified why-chain with countermeasures.

## Tips and variants

- Each why needs evidence, or the chain is storytelling.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
