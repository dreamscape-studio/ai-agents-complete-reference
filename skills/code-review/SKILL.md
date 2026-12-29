---
name: code-review
description: Review code or a patch for correctness, security, and maintainability with numbered, checkable findings. Use before merging or shipping code you did not write, or your own earlier code.
license: MIT
---

# Code Review

## When to use
Before merging a patch, accepting a delivery, or releasing a build.

## Steps
1. Read the claim first: what should this change do, in testable sentences?
2. Run the tests yourself; reading alone is not review. Record commands and results.
3. Check correctness at the edges: empty input, failure paths, concurrency, data loss.
4. Check security: secrets in code, injection, unsafe deserialization, permissions wider than needed.
5. Check scope: files touched beyond the stated paths, duplicated function in two places.
6. Write numbered findings: problem, why it matters, correct pattern. Separate blockers from suggestions.
7. Recheck fixes against the same list; close only on evidence.

## Outputs
Verdict (accept / numbered fixes), test evidence, findings list, explicit NOT TESTED items.

## Limits
Review proves what was checked, not everything. Real-device, load, and production behaviour stay NOT TESTED until run there.

## Example
A connector patch → tests 28/28 run by reviewer, one blocker (tag sanitization accepts arbitrary values), fix rechecked with three probe cases.
