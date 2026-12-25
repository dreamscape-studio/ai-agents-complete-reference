---
name: nosql-data-modeling
description: "Use when: Document/key-value store modeling by access patterns, not normalization."
license: MIT
---

# Nosql Data Modeling

## When to use

Document/key-value store modeling by access patterns, not normalization.

## Inputs

Access patterns list; entity relationships; consistency needs.

## Steps

1. List queries first; model documents to serve them
2. Decide embed vs reference by growth and update patterns
3. Design keys for even distribution and query locality
4. Plan secondary indexes sparingly with write cost
5. Prototype hottest query at scale

## Output

Access-pattern-driven model with prototype evidence.

## Quality checks

- Queries enumerated
- embed/reference justified
- hot partition checked

## Limits

Relational modeling copied into NoSQL yields join emulation pain.
