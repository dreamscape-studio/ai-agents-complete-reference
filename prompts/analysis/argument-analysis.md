# Argument Analysis

**Category:** Analysis

## Purpose

Dissect an argument's structure and strength.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Analyse this argument: [ARGUMENT]. Identify conclusion, premises, hidden assumptions, evidence quality, logical structure, and fallacies if present. Steelman it first (strongest fair version), then critique, then state what evidence would make it convincing. Separate disagreement with premises from disagreement with logic. My current position: [MY_POSITION].

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A steelmanned, structured critique with convincing-evidence criteria.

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
| `[ARGUMENT]` | the text or claim set |
| `[MY_POSITION]` | where you stand, so bias is visible |

## Expected output

A steelmanned, structured critique with convincing-evidence criteria.

## Tips and variants

- Attack the strongest version; weak versions teach nothing.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
