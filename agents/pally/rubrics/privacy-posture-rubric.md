# Pally — Privacy Posture Rubric

[Pally overview](../README.md) | [Rubrics](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Exposure measured, not vibes.

## Criteria

Score each row 0, 1 or 2. A total is less useful than the lowest row: fix that first.

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| Training opt-out state dated | Missing or guessed | Present but unverified | Present and checked against a source |
| Connections inventoried with scopes | Missing or guessed | Present but unverified | Present and checked against a source |
| Memory audited, inferred items handled | Missing or guessed | Present but unverified | Present and checked against a source |
| Revocation tested, secrets never in chat | Missing or guessed | Present but unverified | Present and checked against a source |

## Bands

- **7-8:** trust this pattern; keep the gate anyway.
- **4-6:** usable with one named fix before the next run.
- **0-3:** stop delegating this until the missing pieces exist.

## Evidence

A posture score with next hardening step.

## Pally-specific note

Persistent memory of people, plans and details is documented, and the privacy policy states data may train or evaluate Pally models unless you opt out, with Google data excluded from generalised training. Memory is a convenience and an exposure; audit both.

## Watch out

Feeling private while broadly connected.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
