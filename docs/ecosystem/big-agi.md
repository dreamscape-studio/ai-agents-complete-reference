# Big-AGI multi-model chat client — ecosystem reference

Checked 2027-01-01 against the pinned release v2.2.0 (commit
b8cd3305ed556706d3bb7f6c9e832b2d74938054, 2026-12-23).
Licence/source verification: MIT, full LICENSE text re-read at the
pin 2027-01-01. Stars: 7,193 (measured 2027-01-01). Original
summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

An open-source web chat client for working with several hosted and
local model providers from one interface, with multi-model
conversations and Beam, its side-by-side multi-model comparison
mode, as its distinguishing feature. Self-hostable; you bring your
own provider keys.

- Category: Chat clients
- Source: https://github.com/enricoros/big-AGI
- Licence: MIT (open repository only; hosted Pro tiers — sync, SSO,
  governance — are separate commercial offerings, not in this pin)

## Why it matters for agent builders

- Reference UX for multi-provider, multi-model chat in one surface.
- Patterns for provider abstraction and bring-your-own-key deployment.
- A comparison point against NextChat and other self-hosted chat
  front ends when choosing one.

## Limits and honest caveats

v2.2.0 fixes pre-2.2.0 Vercel request-exposure and pre-2.1.2
API-key exfiltration advisories; the pinned release is the fixed
version — do not pin earlier tags. Feature claims verified against
README at the pin (Beam multi-model, 20+ services/500+ models at
pin, BYO keys, Docker/Vercel self-host); NOT verified against a
running deployment. Provider coverage and UI change quickly between
releases; re-check at merge. MIT covers the open repository only —
do not assume Pro-tier features are available to self-hosters.

## Attribution

Facts above summarise the official source at
https://github.com/enricoros/big-AGI (MIT).
This page is original text under this repository's MIT licence.
