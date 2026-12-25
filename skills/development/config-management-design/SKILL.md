---
name: config-management-design
description: "Use when: Configuration scattered across env vars, files, and code defaults."
license: MIT
---

# Config Management Design

## When to use

Configuration scattered across env vars, files, and code defaults.

## Inputs

Config inventory; environments; secret vs non-secret split.

## Steps

1. Inventory config; classify secret, environment, feature, tuning
2. Validate config at startup; fail fast with clear errors
3. Single typed config object; no scattered env reads
4. Document every key: purpose, default, owner
5. Change process: who can change prod config, audit trail

## Output

Typed validated config with documented keys.

## Quality checks

- Fail-fast validation
- no scattered reads
- changes audited

## Limits

Invalid config discovered at first request, not startup.
