---
name: php-laravel-queue-horizon
description: "Use when: Laravel queues monitored and scaled with Horizon."
license: MIT
---

# PHP Laravel Queue Horizon

Category: languages

## When to use

Laravel queues monitored and scaled with Horizon. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Job types
- Redis
- Workers
- Failure handling

## Steps

1. Separate queues by priority and job duration.
2. Horizon supervisors autoscale workers per queue load.
3. Failed jobs table review and retry tooling process.
4. Job middleware rate limiting and overlap prevention.
5. Unique jobs ShouldBeUnique for dedupe needs.
6. Alert on queue wait time thresholds.

## Outputs

- Horizon-managed queues with failure workflow.

## Limits and pitfalls

- Long jobs block workers; chunk and chain instead.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
