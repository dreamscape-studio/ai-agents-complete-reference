# Quiz Generator With Answer Key

**Category:** Education

## Purpose

Generate a quiz that tests understanding, not trivia.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create a [QUESTION_COUNT]-question quiz on [TOPIC] for [LEVEL], mixing multiple choice, true or false with justification, and short answer. Difficulty should rise through the quiz. Provide an answer key with one-line explanations and note which objective each question tests. Avoid trick questions and ambiguous options.

How to work:
1. Match vocabulary, examples, and pace to the learner's level.
2. Build in a check for understanding, not only content delivery.
3. Name the common misconception this material must confront.

Output format:
A balanced quiz with explained answer key mapped to objectives.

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
| `[QUESTION_COUNT]` | number of questions |
| `[TOPIC]` | subject matter |
| `[LEVEL]` | learner level |

## Expected output

A balanced quiz with explained answer key mapped to objectives.

## Tips and variants

- Write the explanation for each answer; it reveals weak questions instantly.
- Variant: ask for the same material adapted one level up or down, or with a different example context learners recognise.
