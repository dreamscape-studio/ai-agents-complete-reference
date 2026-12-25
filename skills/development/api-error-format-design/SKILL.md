---
name: api-error-format-design
description: "Use when: Clients cannot programmatically handle inconsistent error responses."
license: MIT
---

# API Error Format Design

## When to use

Clients cannot programmatically handle inconsistent error responses.

## Inputs

Current error shapes; client code; HTTP semantics.

## Steps

1. Define one envelope: code, message, details, request ID
2. Map domain errors to status codes consistently
3. Make codes stable and documented; messages free to improve
4. Include field-level details for validation errors
5. Version the format; test clients against it

## Output

Single documented error envelope.

## Quality checks

- All endpoints conform
- codes stable
- validation details structured

## Limits

Do not leak stack traces or SQL in error details.
