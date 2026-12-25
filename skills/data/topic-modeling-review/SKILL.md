---
name: topic-modeling-review
description: "Use when: Document collection themes need extraction humans can validate."
license: MIT
---

# Topic Modeling Review

## When to use

Document collection themes need extraction humans can validate.

## Inputs

Corpus; preprocessing choices; consumer of themes.

## Steps

1. Preprocess: tokenize, stopwords, phrases; document choices
2. Try topic counts; judge coherence and stability
3. Label topics from top docs, not just top words
4. Validate with domain reader sample
5. Track topic prevalence over time if dated

## Output

Topics with human-validated labels.

## Quality checks

- Coherence judged
- labels from documents
- stability checked

## Limits

Top-word lists alone produce plausible nonsense labels.
