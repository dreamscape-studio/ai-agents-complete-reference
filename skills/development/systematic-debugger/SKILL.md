---
name: systematic-debugger
description: "Use when: A bug, crash, flaky test, regression, memory leak, or 'works on my machine' failure needs a proven root cause."
license: MIT
---

# Systematic Debugger

- Source: suhanr/next-gen-claude-skills (`systematic-debugger`)
- Author: Suhanur Rahman (suhanr)
- Licence: MIT
- Source URL: https://github.com/suhanr/next-gen-claude-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

A bug, crash, flaky test, regression, memory leak, or 'works on my machine' failure needs a proven root cause.

## Inputs

Exact error, expected vs actual behavior, version/environment, frequency, recent changes, logs.

## Steps

1. Define the failure precisely from evidence, not memory.
2. Reproduce it with a command or test; for intermittent failures raise the rate by looping, pinning seeds, controlling time/order, or adding load.
3. Minimize code, data, and configuration until the smallest case still fails.
4. Localize by bisection over time (git bisect), code, data, or layers with boundary logging/assertions.
5. Write 2-3 ranked hypotheses and design an experiment that can falsify one; change one variable at a time.
6. Confirm the mechanism predicts when the failure does and does not occur.
7. Apply the smallest fix for the cause, add a regression test that fails before and passes after, and run the wider suite.

## Outputs

Symptom, root cause, evidence/repro, fix, regression test, prevention guard, and explicit not-verified items.

## Limits and pitfalls

No fix before reproduction and explanation. Never mask flakiness with blind retries or sleeps, and verify the edited build is the one being run.
