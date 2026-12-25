---
name: rollback-plan-writing
description: "Use when: A release needs a credible retreat path before it ships."
license: MIT
---

# Rollback Plan Writing

## When to use

A release needs a credible retreat path before it ships.

## Inputs

Change scope; data migrations; external dependencies.

## Steps

1. Identify irreversible steps explicitly
2. Snapshot/backup before irreversible operations
3. Write rollback steps in execution order with owners
4. Define decision triggers and who can call rollback
5. Rehearse on staging with production-like data

## Output

Rollback plan with triggers and rehearsal.

## Quality checks

- Irreversible steps named
- rehearsal done
- decision owner clear

## Limits

Forward-fix only is a decision; state it, do not discover it.
