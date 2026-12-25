---
name: owasp-top10-code-review
description: "Use when: Web app security review against OWASP Top 10."
license: MIT
---

# Owasp Top10 Code Review

Category: security

## When to use

Web app security review against OWASP Top 10. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Codebase
- Auth flows
- Data sensitivity

## Steps

1. Trace user input to sinks: SQL, HTML, shell, file paths.
2. Verify authorisation checks on every object access (IDOR).
3. Review session management: rotation, timeout, cookie flags.
4. Check security headers and TLS configuration.
5. Audit dependencies with SCA tooling and update cadence.
6. Log security events without sensitive data.

## Outputs

- Findings mapped to OWASP categories with severity.

## Limits and pitfalls

- Checklist review misses business logic flaws; threat model too.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
