---
name: data-dictionary-creation
description: "Use when: Field meanings tribal knowledge must become reference."
license: MIT
---

# Data Dictionary Creation

## When to use

Field meanings tribal knowledge must become reference.

## Inputs

Schema; domain experts; sample values.

## Steps

1. Define each field: meaning, type, allowed values, source
2. Note derivation logic for computed fields
3. Include example values and null meaning
4. Flag deprecated fields with replacement
5. Publish beside data; version with schema

## Output

Data dictionary versioned with schema.

## Quality checks

- Null meaning stated
- derivations documented
- deprecations flagged

## Limits

Dictionary written once and never updated misleads confidently.
