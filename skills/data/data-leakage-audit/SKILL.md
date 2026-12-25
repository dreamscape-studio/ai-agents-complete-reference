---
name: data-leakage-audit
description: "Use when: Suspiciously great model scores suggest leakage."
license: MIT
---

# Data Leakage Audit

## When to use

Suspiciously great model scores suggest leakage.

## Inputs

Features; target definition; data timestamps.

## Steps

1. Check each feature timestamp vs prediction moment
2. Hunt target-derived fields and post-outcome proxies
3. Verify preprocessing fit on train only
4. Test performance drop when suspect features removed
5. Add leakage checks to pipeline review checklist

## Output

Leakage audit with feature-by-feature verdicts.

## Quality checks

- Timestamps checked
- preprocessing fold-safe
- suspects tested

## Limits

Leakage discovered after deployment destroys trust in all metrics.
