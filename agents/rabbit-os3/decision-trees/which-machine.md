# rabbit OS3 decision tree — Which connected computer should run this?

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## Walk the tree

**1. Which machine holds the authoritative files?**

That machine, by name; partial copies do not substitute.

**2. Is it online and permitted for this data class?**

No: queue with a deadline or reschedule. Yes: continue.

**3. Does the task cross work/personal boundaries?**

Yes: split it; never copy across to make it convenient. No: run scoped to one folder.

## Stop rule

If any answer is unknown, the decision is 'not yet': gather the missing fact instead of guessing, and mark unconfirmed product behaviour NOT VERIFIED.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
