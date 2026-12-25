---
name: xss-output-encoding
description: "Use when: Cross-site scripting via user content rendering."
license: MIT
---

# XSS Output Encoding

Category: security

## When to use

Cross-site scripting via user content rendering. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Templates
- Rich text
- Dom sinks

## Steps

1. Contextual encoding: HTML, attribute, JS, URL contexts differ.
2. Sanitise rich text with DOMPurify allowlist profiles.
3. Avoid innerHTML with user data; use textContent.
4. Deploy Content-Security-Policy report-only then enforce.
5. Set HttpOnly cookies so XSS cannot steal sessions.
6. Test payloads in stored, reflected and DOM vectors.

## Outputs

- XSS defences layered encoding plus CSP.

## Limits and pitfalls

- CSP with unsafe-inline negates much protection.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
