---
name: auth-flow-design
description: "Use when: Login/session flow needs security without hostile UX."
license: MIT
---

# Auth Flow Design

## When to use

Login/session flow needs security without hostile UX.

## Inputs

User types; threat model; platform constraints.

## Steps

1. Choose flow: password, magic link, OAuth, passkeys by audience
2. Design session lifetime, refresh, and revocation
3. Add MFA enrollment and recovery paths
4. Rate-limit and lock out credential stuffing attempts
5. Specify error messages that do not enumerate accounts

## Output

Auth flow spec incl. recovery and abuse controls.

## Quality checks

- Revocation possible
- recovery not weaker than login
- enumeration prevented

## Limits

Recovery flow weaker than login negates login security.
