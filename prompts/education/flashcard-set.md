# Flashcard Set

**Category:** Education

## Purpose

Make flashcards that force recall instead of recognition.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Create [COUNT] flashcards on [TOPIC] for [LEVEL]. Each card: a question that requires recall or application (not yes or no), a concise answer, and a memory hook or example. Order from foundational to integrative, and flag cards that commonly get confused with each other.

How to work:
1. Match vocabulary, examples, and pace to the learner's level.
2. Build in a check for understanding, not only content delivery.
3. Name the common misconception this material must confront.

Output format:
A recall-based flashcard set with hooks and confusion flags.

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
| `[COUNT]` | number of cards |
| `[TOPIC]` | subject |
| `[LEVEL]` | learner level |

## Expected output

A recall-based flashcard set with hooks and confusion flags.

## Tips and variants

- If the answer is visible in the question, rewrite the question.
- Variant: ask for the same material adapted one level up or down, or with a different example context learners recognise.
