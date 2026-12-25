# Pally — Alerts Firing Too Often

[Pally overview](../README.md) | [Troubleshooting](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Tighten importance rules one at a time.

## Symptoms

Tighten importance rules one at a time. You notice it in the thread first: wrong totals, noisy alerts, missing evidence or a summary you cannot verify.

## Checks, in order

1. Inspect the quote that triggered each alert.
2. Narrow sender and topic definitions.
3. Add cooldowns to event alerts.
4. Protect quiet hours, shrink the exception.

## Fix and prevent

Apply the smallest fix that addresses the first failed check, then change one standing rule so the same failure needs a new cause next time. If money or messages in your name are involved, stop the task and revoke the relevant access before diagnosing further.

## Evidence it is fixed

Alerts you trust again.

## Pally-specific note

The free core is documented at $0 with an unpublished numerical usage limit that refills through the week, and chat continues at the limit. Track your own task volume; do not assume a quota that Pally has not published.

## Watch out

Disabling alerts entirely after fatigue.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
