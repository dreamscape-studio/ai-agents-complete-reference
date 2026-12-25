# Running an A/B Test You Can Trust Playbook

[← Playbooks index](README.md)

## Goal

Design an experiment whose result you would bet budget on, with a decision rule fixed in advance.

## Prerequisites

- Enough traffic to detect a meaningful effect in a reasonable time
- One primary metric tied to money or retention
- Analytics verified to record the metric correctly

## Phases

### Phase 1: Define before launching

1. Write the hypothesis, primary metric, and minimum effect worth acting on.
2. Calculate required sample size and duration, covering full weekly cycles.

### Phase 2: Build cleanly

1. Change one thing, check both variants on real devices, and verify tracking fires once.
2. Exclude internal traffic and bots from the analysis.

### Phase 3: Run without peeking

1. Let the test reach its planned size; daily checking inflates false positives.
2. Watch only for breakage, not for early winners.

### Phase 4: Decide and document

1. Apply the pre-agreed rule even if the result disappoints.
2. Record setup, result, and decision where the next tester will find it.

## Checkpoints

- [ ] Sample size and duration fixed before launch
- [ ] Primary metric decided the outcome, not a flattering secondary
- [ ] Result documented with enough detail to replicate

## Common errors

- Stopping early when a variant looks ahead
- Testing five changes and crediting one
- Running on traffic too small to conclude anything
