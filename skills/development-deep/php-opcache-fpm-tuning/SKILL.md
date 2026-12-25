---
name: php-opcache-fpm-tuning
description: "Use when: PHP-FPM workers exhaust memory or CPU under load."
license: MIT
---

# PHP Opcache Fpm Tuning

Category: languages

## When to use

PHP-FPM workers exhaust memory or CPU under load. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Traffic pattern
- Opcache stats
- Pool config

## Steps

1. Enable OPcache with validate_timestamps off in production.
2. Size pm.max_children from per-process RSS, not guesswork.
3. Use pm=dynamic with spare servers matched to traffic ramps.
4. Monitor slow log with request_slowlog_timeout for hot scripts.
5. Preload framework classes with opcache.preload where supported.
6. Separate pools per site to isolate noisy neighbours.

## Outputs

- FPM pool sized from measured memory.

## Limits and pitfalls

- Too many children cause swapping that looks like CPU slowness.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
