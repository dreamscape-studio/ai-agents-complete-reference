---
name: prompt-eval-dataset-design
description: "Use when: LLM feature needs evaluation set before prompt/model changes."
license: MIT
---

# Prompt Eval Dataset Design

## When to use

LLM feature needs evaluation set before prompt/model changes.

## Inputs

Use cases; failure modes; production samples.

## Steps

1. Collect representative inputs incl. edge/adversarial cases
2. Define expected behavior rubric per case type
3. Automate scoring: exact, rubric-judge, human sample
4. Version eval set; grow from production failures
5. Gate prompt/model changes on eval regression

## Output

Eval dataset with rubric and regression gate.

## Quality checks

- Edge cases included
- scoring defined
- changes gated

## Limits

Prompt tweaks judged by three hand-picked examples regress silently.
