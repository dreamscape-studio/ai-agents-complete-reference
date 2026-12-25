# Pally — Automation Quality Rubric

[Pally overview](../README.md) | [Rubrics](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Quiet, precise and expirable.

## Criteria

Score each row 0, 1 or 2. A total is less useful than the lowest row: fix that first.

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| Trigger precise enough to test | Missing or guessed | Present but unverified | Present and checked against a source |
| Alert carries old value, new value, time | Missing or guessed | Present but unverified | Present and checked against a source |
| Cooldown prevents spam | Missing or guessed | Present but unverified | Present and checked against a source |
| Expiry and stop condition recorded | Missing or guessed | Present but unverified | Present and checked against a source |

## Bands

- **7-8:** trust this pattern; keep the gate anyway.
- **4-6:** usable with one named fix before the next run.
- **0-3:** stop delegating this until the missing pieces exist.

## Evidence

Automations that earn their interruptions.

## Pally-specific note

Pally has its own phone number and email address and can place outbound calls to businesses, documented as included in the free core. A call is still an action in your name: script it, bound it, and demand a report of who said what.

## Watch out

Alerts scored by frequency instead of value.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
