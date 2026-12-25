---
name: retention-policy-implementation
description: "Use when: Data kept forever creates cost and legal exposure."
license: MIT
---

# Retention Policy Implementation

## When to use

Data kept forever creates cost and legal exposure.

## Inputs

Data inventory; legal retention requirements; systems list.

## Steps

1. Map each data class to retention period and legal basis
2. Implement deletion/anonymization jobs per class
3. Handle backups and replicas in deletion scope
4. Log deletions for audit without keeping deleted content
5. Exception process for legal holds

## Output

Retention jobs with audit log and hold process.

## Quality checks

- Legal basis per class
- backups in scope
- holds honored

## Limits

Deleting from primary while backups retain forever defeats policy.
