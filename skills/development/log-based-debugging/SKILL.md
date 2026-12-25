---
name: log-based-debugging
description: "Use when: Production issue must be diagnosed from logs alone."
license: MIT
---

# Log Based Debugging

## When to use

Production issue must be diagnosed from logs alone.

## Inputs

Log access; correlation IDs; incident timeline.

## Steps

1. Reconstruct timeline by correlation/request ID
2. Compare failing vs succeeding request paths
3. Check log gaps where decisions happen silently
4. Form hypothesis; verify against a second incident instance
5. Add missing log points permanently after diagnosis

## Output

Diagnosis with timeline evidence and logging gaps closed.

## Quality checks

- Failing/succeeding contrasted
- hypothesis checked twice
- new logs structured

## Limits

Never log secrets or personal data while adding diagnostics.
