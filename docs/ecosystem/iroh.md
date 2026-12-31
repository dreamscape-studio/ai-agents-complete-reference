# iroh peer-to-peer networking (n0) — ecosystem reference

Checked 2026-12-31. Licence/source verification: LICENSE-MIT and LICENSE-APACHE files read directly (dual licence); 13,511 stars measured 2026-12-31 via GitHub API.
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

A Rust peer-to-peer networking library: applications dial each other by public key instead of IP address, with NAT traversal, relay fallback and end-to-end encrypted QUIC connections - a transport building block for local-first agent apps.

- Category: Transport
- Source: https://github.com/n0-computer/iroh
- Licence: MIT OR Apache-2.0 (dual)

## Why it matters for agent builders

- Key-based addressing removes DNS and port-forwarding from the user experience.
- Relays help peers connect but cannot read the encrypted payload; self-hosting relays is supported.
- Dual MIT/Apache-2.0 licensing fits both permissive and copyleft-adjacent stacks.

## Limits and honest caveats

Peer-to-peer does not remove operations: relay capacity, discovery, abuse handling and key recovery are still yours to design. Mobile background limits can break long-lived connections - test on real devices.

## Attribution

Facts above summarise the official source at https://github.com/n0-computer/iroh (MIT OR Apache-2.0 (dual)).
This page is original text under this repository's MIT licence.
