# Fallacy Check

**Category:** Analysis

## Purpose

Spot reasoning errors in persuasive content.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Check this content for logical fallacies and manipulation techniques: [CONTENT]. Source and intent: [SOURCE]. For each issue found: quote the passage, name the fallacy in plain language, explain how it misleads, and rewrite the point fairly if a legitimate point exists underneath. Also note what the content gets right.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A passage-level fallacy audit with fair rewrites.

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
| `[CONTENT]` | text, speech, or ad copy |
| `[SOURCE]` | who produced it and why |

## Expected output

A passage-level fallacy audit with fair rewrites.

## Tips and variants

- Naming a fallacy is not refuting a conclusion; check the evidence too.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
