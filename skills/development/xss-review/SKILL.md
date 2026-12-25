---
name: xss-review
description: "Use when: User content rendered in pages may execute attacker script."
license: MIT
---

# XSS Review

## When to use

User content rendered in pages may execute attacker script.

## Inputs

Rendering paths; rich text features; CSP headers.

## Steps

1. Trace user content to DOM sinks: innerHTML, templates, attributes
2. Encode by context; sanitize rich text with allowlist sanitizer
3. Deploy CSP as defense in depth, report-only first
4. Check stored, reflected, and DOM-based variants
5. Test payloads in staging incl. attribute contexts

## Output

XSS review with encoding fixes and CSP plan.

## Quality checks

- Sinks inventoried
- sanitizer allowlist reviewed
- CSP staged

## Limits

Sanitizing on input corrupts legitimate content; encode on output.
