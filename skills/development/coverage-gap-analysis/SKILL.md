---
name: coverage-gap-analysis
description: "Use when: Coverage looks fine but risky paths stay untested."
license: MIT
---

# Coverage Gap Analysis

## When to use

Coverage looks fine but risky paths stay untested.

## Inputs

Coverage by file/branch; bug locations; criticality.

## Steps

1. Overlay coverage with change frequency and incidents
2. Inspect uncovered error/boundary branches first
3. Separate dead code from untested live code
4. Test highest-risk gaps, not easiest percentage
5. Report risk coverage, not just line percent

## Output

Risk-ranked untested paths; tests for top gaps.

## Quality checks

- Gaps tied to risk evidence
- dead code handled
- percent contextualized

## Limits

Do not chase 100 percent over trivial/generated code.
