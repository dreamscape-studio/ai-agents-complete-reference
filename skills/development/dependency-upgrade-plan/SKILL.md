---
name: dependency-upgrade-plan
description: "Use when: Dependencies lag years behind; upgrades feel risky."
license: MIT
---

# Dependency Upgrade Plan

## When to use

Dependencies lag years behind; upgrades feel risky.

## Inputs

Lockfiles; changelogs; test coverage; security advisories.

## Steps

1. Inventory versions vs latest; flag end-of-life packages
2. Upgrade in small batches: patch, minor, then major separately
3. Read breaking-change notes against actual usage
4. Let CI plus staging soak validate each batch
5. Schedule recurring upgrade cadence to prevent re-lagging

## Output

Staged upgrade plan with cadence.

## Quality checks

- Batches small
- breaking notes checked
- cadence scheduled

## Limits

Upgrading everything at once makes failures undebuggable.
