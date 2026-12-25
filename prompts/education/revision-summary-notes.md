# Revision Summary Notes

**Category:** Education

## Purpose

Compress a topic into notes built for recall.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Turn this material into revision notes on [TOPIC] for [LEVEL]: [MATERIAL]. Structure: one-paragraph overview, key concepts with definitions, relationships between concepts, worked example or case, common exam traps, and ten self-test questions with answers separated at the end. Keep it scannable; no paragraph longer than three lines.

How to work:
1. Match vocabulary, examples, and pace to the learner's level.
2. Build in a check for understanding, not only content delivery.
3. Name the common misconception this material must confront.

Output format:
Scannable revision notes ending in self-test questions.

Quality checks before you finish:
- Objectives are observable and the activities actually serve them.
- Examples are concrete and culturally fair to the learners.
- Answers and explanations are provided wherever questions are set.

Constraints:
- Support learning rather than completing assessed work for a student where that would breach academic integrity.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[TOPIC]` | subject |
| `[LEVEL]` | learner level |
| `[MATERIAL]` | notes, chapter, or slides text |

## Expected output

Scannable revision notes ending in self-test questions.

## Tips and variants

- Self-test questions are the notes; the rest is reference.
- Variant: ask for the same material adapted one level up or down, or with a different example context learners recognise.
