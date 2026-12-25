---
name: password-storage-review
description: "Use when: Credential storage must resist offline cracking after a breach."
license: MIT
---

# Password Storage Review

## When to use

Credential storage must resist offline cracking after a breach.

## Inputs

Auth code; hash algorithm/parameters; reset flow.

## Steps

1. Verify modern KDF (argon2/bcrypt/scrypt) with tuned cost
2. Check per-user salt and pepper handling
3. Ensure reset tokens are single-use, expiring, hashed at rest
4. Rate-limit online guessing; screen breached passwords
5. Plan rehash-on-login for parameter upgrades

## Output

Credential storage audit with upgrade path.

## Quality checks

- KDF cost benchmarked
- reset tokens hashed
- breached-password screening on

## Limits

Fast hashes like SHA-256 are password-cracking invitations.
