---
name: pii-masking-design
description: "Use when: Non-production environments expose personal data."
license: MIT
---

# PII Masking Design

## When to use

Non-production environments expose personal data.

## Inputs

Data inventory; environments; masking requirements.

## Steps

1. Classify PII fields per table
2. Choose masking: tokenize, hash, redact, synthetic replacement
3. Preserve referential consistency across tables
4. Keep format validity so tests still pass
5. Verify no original PII in masked copy via scans

## Output

Masked datasets with consistency and scan proof.

## Quality checks

- Consistency preserved
- formats valid
- scan clean

## Limits

Masking names but leaving emails/IDs re-identifies people.
