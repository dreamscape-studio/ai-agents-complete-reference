---
name: range-and-format-validation
description: "Use when: Values outside plausible ranges/formats enter downstream systems."
license: MIT
---

# Range And Format Validation

## When to use

Values outside plausible ranges/formats enter downstream systems.

## Inputs

Field specs; domain ranges; format patterns.

## Steps

1. Define ranges from domain, not observed min/max alone
2. Regex/format checks for codes, emails, IDs with check digits
3. Quarantine violations with counts per rule
4. Feed violation patterns back to source owners
5. Tighten rules as sources improve

## Output

Validation rules with quarantine and source feedback.

## Quality checks

- Domain-based ranges
- check digits verified
- violations counted

## Limits

Observed min/max as limits rejects legitimate new extremes.
