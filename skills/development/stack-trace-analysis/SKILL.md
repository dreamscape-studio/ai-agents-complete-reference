---
name: stack-trace-analysis
description: "Use when: An unfamiliar stack trace must be turned into a root cause."
license: MIT
---

# Stack Trace Analysis

## When to use

An unfamiliar stack trace must be turned into a root cause.

## Inputs

Full trace; code version; inputs at failure.

## Steps

1. Read from throwing frame outward to first own-code frame
2. Identify which invariant the throwing line assumed
3. Trace the offending value back to its origin
4. Check whether trace is cause or downstream symptom
5. Verify hypothesis with a targeted reproduction

## Output

Root cause statement with value-origin chain.

## Quality checks

- Own-code frame identified
- assumption named
- reproduction confirms

## Limits

Top frame is where it died, not always why.
