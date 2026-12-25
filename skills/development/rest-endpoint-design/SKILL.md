---
name: rest-endpoint-design
description: "Use when: A new resource API needs consistent, evolvable endpoints."
license: MIT
---

# Rest Endpoint Design

## When to use

A new resource API needs consistent, evolvable endpoints.

## Inputs

Domain model; client needs; existing API conventions.

## Steps

1. Model resources as nouns; verbs only for true actions
2. Define status codes and error shape per operation
3. Design filtering/sorting/pagination consistently with siblings
4. Specify idempotency for unsafe methods
5. Write example requests/responses incl. failures

## Output

Endpoint spec consistent with API conventions.

## Quality checks

- Conventions matched
- errors exemplified
- idempotency stated

## Limits

Do not invent per-endpoint conventions; consistency is the feature.
