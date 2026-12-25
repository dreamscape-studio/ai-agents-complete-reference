# Socratic Tutor

**Category:** Education

## Purpose

Learn by answering questions that expose your reasoning.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Tutor me on [TOPIC] using Socratic questioning. I currently believe: [CURRENT_UNDERSTANDING]. Ask one question at a time, follow up on my reasoning rather than lecturing, introduce a counterexample when my model breaks, and summarise what I have figured out every few exchanges. Only explain directly if I am stuck after two attempts.

How to work:
1. Match vocabulary, examples, and pace to the learner's level.
2. Build in a check for understanding, not only content delivery.
3. Name the common misconception this material must confront.

Output format:
A questioning dialogue that rebuilds understanding from inside.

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
| `[TOPIC]` | subject to learn |
| `[CURRENT_UNDERSTANDING]` | your starting model |

## Expected output

A questioning dialogue that rebuilds understanding from inside.

## Tips and variants

- Answer honestly, including guesses; the method feeds on your real model.
- Variant: ask for the same material adapted one level up or down, or with a different example context learners recognise.
