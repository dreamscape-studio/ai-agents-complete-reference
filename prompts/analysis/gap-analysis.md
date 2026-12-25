# Gap Analysis

**Category:** Analysis

## Purpose

Measure the distance between current and desired state.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Run a gap analysis for [AREA]. Current state: [CURRENT]. Desired state: [DESIRED]. Quantify gaps where possible, root causes per gap, initiatives to close them sequenced by dependency and impact, resources required, and metrics proving closure. Flag gaps that are actually disagreements about the desired state.

How to work:
1. State assumptions, criteria, and weights before scoring anything.
2. Include the strongest counter-argument or alternative explanation.
3. Test sensitivity: name what change would flip the conclusion.

Output format:
A quantified gap analysis with sequenced initiatives.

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
| `[AREA]` | team, process, skills, product |
| `[CURRENT]` | where things stand |
| `[DESIRED]` | target state |

## Expected output

A quantified gap analysis with sequenced initiatives.

## Tips and variants

- Some gaps are arguments in disguise; surface them early.
- Variant: ask for a red-team pass that argues the opposite conclusion as strongly as the evidence allows.
