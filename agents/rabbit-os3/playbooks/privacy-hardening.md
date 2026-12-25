# rabbit OS3 playbook — Privacy hardening pass

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## Phases

1. Map data flows to rabbit, providers and machines
2. Correct memory and delete stale items
3. Rotate any secret that ever reached chat
4. Narrow folder scopes and revoke stale connections
5. Mark retention unknowns NOT VERIFIED and route sensitive work accordingly

## Checkpoint

After each phase, record evidence and cost before continuing; a phase without evidence is repeated or the playbook stops.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
