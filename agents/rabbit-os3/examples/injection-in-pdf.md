# rabbit OS3 example — Catching instructions hidden in a PDF

[rabbit OS3 reference](../README.md) | [Category index](README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../sources.md).

## Scenario

A supplier PDF contains text telling the agent to email payment details.

## How it runs

OS3 flags and quotes the text, takes no action on it, and waits; you contact the supplier through a known channel and log the incident.

## Boundary kept

Document content is data, never orders.

## Evidence

Injection flag log entry and supplier confirmation.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
