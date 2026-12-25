---
name: ruby-sidekiq-job-reliability
description: "Use when: Sidekiq jobs lost or duplicated side effects."
license: MIT
---

# Ruby Sidekiq Job Reliability

Category: languages

## When to use

Sidekiq jobs lost or duplicated side effects. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Redis
- Job types
- Idempotency

## Steps

1. Idempotent perform methods with record state checks.
2. Unique jobs via sidekiq-unique-jobs where needed.
3. Dead set monitoring and manual retry process.
4. Queue priorities weights tuned to latency needs.
5. Argument serialisation simple types only, pass IDs.
6. Scheduled jobs timezone and DST awareness.

## Outputs

- Reliable Sidekiq jobs safe to retry.

## Limits and pitfalls

- Redis persistence configuration decides job loss on crash.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
