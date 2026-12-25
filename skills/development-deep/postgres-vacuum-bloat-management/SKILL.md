---
name: postgres-vacuum-bloat-management
description: "Use when: Postgres tables bloat and queries slow over time."
license: MIT
---

# Postgres Vacuum Bloat Management

Category: databases

## When to use

Postgres tables bloat and queries slow over time. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Table sizes
- Update patterns
- Autovacuum settings

## Steps

1. Check pg_stat_user_tables n_dead_tup and last_autovacuum.
2. Tune autovacuum scale factor per hot table.
3. Use pg_repack for online bloat removal without long locks.
4. Reduce update churn: HOT updates via fillfactor headroom.
5. Monitor transaction ID wraparound age on databases.
6. Alert on dead tuple ratio before performance drops.

## Outputs

- Bloat controlled with tuned autovacuum.

## Limits and pitfalls

- Long-running transactions block vacuum cleanup globally.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
