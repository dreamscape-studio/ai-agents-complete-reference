---
name: environment-parity-audit
description: "Use when: Works-on-my-machine gaps between dev, staging, production."
license: MIT
---

# Environment Parity Audit

## When to use

Works-on-my-machine gaps between dev, staging, production.

## Inputs

Environment configs; dependency versions; data shapes.

## Steps

1. Diff runtime versions, env vars, and feature flags across envs
2. Compare data volume/shape, not just schema
3. Containerize or pin versions to eliminate drift
4. Seed staging with production-like anonymized data
5. Add smoke checks per environment post-deploy

## Output

Parity report with drift fixes.

## Quality checks

- Versions pinned
- config diff reviewed
- smoke checks automated

## Limits

Staging with toy data hides production-scale bugs.
