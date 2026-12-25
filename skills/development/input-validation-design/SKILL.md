---
name: input-validation-design
description: "Use when: Untrusted input reaches business logic unchecked."
license: MIT
---

# Input Validation Design

## When to use

Untrusted input reaches business logic unchecked.

## Inputs

Input surfaces; domain constraints; error UX.

## Steps

1. Validate at boundary: type, range, format, length
2. Distinguish syntax validation from business-rule checks
3. Return field-level errors clients can render
4. Reject unknown fields where strictness matters
5. Fuzz boundary with malformed payloads

## Output

Boundary validation with field-level errors.

## Quality checks

- Malformed input rejected early
- errors renderable
- fuzz cases pass

## Limits

Client-side validation is UX, never security.
