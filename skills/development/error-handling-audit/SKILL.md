---
name: error-handling-audit
description: "Use when: Failures are swallowed, double-reported, or confusing to users."
license: MIT
---

# Error Handling Audit

## When to use

Failures are swallowed, double-reported, or confusing to users.

## Inputs

Error paths; production logs; user error copy.

## Steps

1. Inventory catch blocks: swallowed, logged-continued, rethrown, converted
2. Flag catches hiding programming errors
3. Enforce per layer: handle, enrich, or propagate, never all three
4. Check user messages: what happened, what to do, no internals leaked
5. Test top failure modes found

## Output

Ranked error-path defects with per-layer fixes.

## Quality checks

- No unjustified empty catches
- each error logged once with context
- copy reviewed

## Limits

No retries added without idempotency analysis.
