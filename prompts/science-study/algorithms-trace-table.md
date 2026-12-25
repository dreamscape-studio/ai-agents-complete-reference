# Algorithms and Trace Tables

**Category:** Science Study

## Purpose

Trace an algorithm line by line to find its output and bugs.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Trace this algorithm [ALGORITHM] with inputs [INPUTS] for [LEVEL]. Build a trace table variable by variable, state final output, then find what happens with edge-case input [EDGE_CASE] and suggest a fix if it fails.

How to work:
1. State the concept or question and the level before explaining.
2. Show method and units at every step, not just final answers.
3. Finish with questions that test understanding, answers separated from questions.

Output format:
A complete trace table with edge-case analysis.

Quality checks before you finish:
- Units, significant figures, and terminology are correct for the level.
- Each claim follows from the step before it; no leap is left unexplained.
- Common misconceptions are named and corrected.

Constraints:
- Do not invent data, constants, or exam requirements; flag anything to verify against the syllabus or textbook.
- Keep practical work safe and supervised where the activity requires it.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[ALGORITHM]` | algorithm, with exact names, dates, and numbers where relevant |
| `[INPUTS]` | inputs, with exact names, dates, and numbers where relevant |
| `[LEVEL]` | school, exam, or experience level |
| `[EDGE_CASE]` | edge case, with exact names, dates, and numbers where relevant |

## Expected output

A complete trace table with edge-case analysis.

## Tips and variants

- Say your exam board or course level so depth and vocabulary match.
- Variant: ask to be quizzed one question at a time, with hints before answers.
