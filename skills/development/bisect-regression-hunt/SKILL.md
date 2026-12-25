---
name: bisect-regression-hunt
description: "Use when: A regression appeared somewhere in a long commit range."
license: MIT
---

# Bisect Regression Hunt

## When to use

A regression appeared somewhere in a long commit range.

## Inputs

Known good/bad commits; automated reproduction test.

## Steps

1. Write or script a fast pass/fail reproduction first
2. Bisect with the script driving each step
3. Confirm culprit commit by reverting it alone
4. Read culprit diff for the mechanism, not just blame
5. Add regression test at the culprit behavior

## Output

Culprit commit with mechanism explained.

## Quality checks

- Scripted bisect
- revert confirms
- regression test added

## Limits

Manual bisect with flaky reproduction misleads; automate first.
