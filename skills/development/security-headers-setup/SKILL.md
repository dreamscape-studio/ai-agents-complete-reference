---
name: security-headers-setup
description: "Use when: Missing browser security headers leave cheap protections unused."
license: MIT
---

# Security Headers Setup

## When to use

Missing browser security headers leave cheap protections unused.

## Inputs

Response headers; CSP needs; TLS setup.

## Steps

1. Add HSTS, X-Content-Type-Options, frame protection
2. Build CSP from actual resource inventory, report-only first
3. Set Referrer-Policy and Permissions-Policy deliberately
4. Verify headers on error pages and API responses too
5. Monitor CSP violation reports after enforcement

## Output

Header set verified across response types.

## Quality checks

- CSP enforced after report phase
- error pages covered
- violations monitored

## Limits

Copy-pasted CSP that breaks the app gets removed entirely.
