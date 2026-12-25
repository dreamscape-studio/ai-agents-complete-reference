---
name: sensitive-data-classification
description: "Use when: Data sensitivity unknown; handling rules cannot apply."
license: MIT
---

# Sensitive Data Classification

## When to use

Data sensitivity unknown; handling rules cannot apply.

## Inputs

Data inventory; regulatory context; systems.

## Steps

1. Classify: public, internal, confidential, regulated
2. Map classification to handling: encryption, access, retention
3. Find regulated data in unexpected places (logs, exports)
4. Assign owner per dataset for classification upkeep
5. Re-scan periodically for new sensitive fields

## Output

Classification map with handling rules.

## Quality checks

- Unexpected locations found
- handling per class
- owners assigned

## Limits

Classifying database but ignoring exports/logs leaves holes.
