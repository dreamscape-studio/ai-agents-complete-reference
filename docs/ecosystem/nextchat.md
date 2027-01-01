# NextChat cross-platform chat client — ecosystem reference

Checked 2027-01-01 against the pinned release v2.16.1 (commit
557a2cce357749c6fb3176d42e03ff6f7de4d355, 2025-07-29).
Licence/source verification: MIT, full LICENSE text re-read at the
pin 2027-01-01. Stars: 88,968 (measured 2027-01-01). Original
summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

An open-source, cross-platform chat client (web and desktop) for
hosted model providers, known for prompt "masks"/presets, local-first
chat storage and one-click deployment options. You bring your own
provider keys.

- Category: Chat clients
- Source: https://github.com/ChatGPTNextWeb/NextChat
- Licence: MIT (this repository only; the Enterprise Edition — admin
  panel, permissions, branding — is a separate commercial product)

## Why it matters for agent builders

- Reference UX for lightweight, local-first chat with reusable
  prompt presets.
- Patterns for cross-platform packaging of a chat front end.
- A comparison point against Big-AGI and other self-hosted chat
  front ends when choosing one.

## Limits and honest caveats

**Stale-pin security warning: do not deploy v2.16.1 as-is.**
v2.16.1 (2025-07-29) is the latest tagged release but is stale; a
security fix for unauthenticated MCP actions landed on main in
Oct 2026 and is NOT in v2.16.1. Reference or adapt patterns only, or
re-pin to a fixed release before any deployment recommendation.
Feature claims verified against README at the pin (masks, local
browser storage, Tauri desktop, one-click Vercel); NOT verified
against a running deployment. Stale-pin warning above stands.

## Attribution

Facts above summarise the official source at
https://github.com/ChatGPTNextWeb/NextChat (MIT).
This page is original text under this repository's MIT licence.
