---
name: merge-conflict-resolution
description: "Use when: Conflicts block integration; resolutions introduce regressions."
license: MIT
---

# Merge Conflict Resolution

## When to use

Conflicts block integration; resolutions introduce regressions.

## Inputs

Conflicting branches; tests; intent of both sides.

## Steps

1. Understand both sides intent before touching conflict markers
2. Resolve semantically, not by picking a side wholesale
3. Re-run tests covering both changes
4. Check for duplicated or dropped logic after resolution
5. Communicate resolution to both authors for review

## Output

Semantically merged code with both intents preserved.

## Quality checks

- Both test sets pass
- authors reviewed
- no silent drops

## Limits

Accept-ours/theirs wholesale deletes someone's work.
