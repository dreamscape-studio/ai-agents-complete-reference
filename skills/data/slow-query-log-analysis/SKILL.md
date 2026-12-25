---
name: slow-query-log-analysis
description: "Use when: Slow query log needs turning into prioritized fixes."
license: MIT
---

# Slow Query Log Analysis

## When to use

Slow query log needs turning into prioritized fixes.

## Inputs

Slow log; query digest tooling; traffic context.

## Steps

1. Digest queries by normalized fingerprint
2. Rank by total time, not single slowest execution
3. Correlate spikes with deploys/traffic events
4. Fix top fingerprints: index, rewrite, or cache
5. Track fingerprint total time week over week

## Output

Prioritized slow-query fixes by total time.

## Quality checks

- Fingerprint ranking
- spikes correlated
- trend tracked

## Limits

One 30s query monthly matters less than 100ms query a million times.
