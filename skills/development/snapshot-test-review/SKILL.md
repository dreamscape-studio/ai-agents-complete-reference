---
name: snapshot-test-review
description: "Use when: Snapshots rubber-stamp changes or fail on cosmetic edits."
license: MIT
---

# Snapshot Test Review

## When to use

Snapshots rubber-stamp changes or fail on cosmetic edits.

## Inputs

Snapshot suite; churn in reviews.

## Steps

1. Check what each snapshot pins: structure vs incidental formatting
2. Shrink to meaningful fragment, not whole pages
3. Replace logic-output snapshots with explicit assertions
4. Rule: snapshot diffs read, never bulk-accepted
5. Delete snapshots nobody can explain

## Output

Lean snapshots reviewers actually read.

## Quality checks

- Size reduced
- logic asserted explicitly
- bulk-accept addressed

## Limits

Always-updated snapshot is a changelog, not a test.
