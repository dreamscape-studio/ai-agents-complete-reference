# Centrifugo real-time messaging server — ecosystem reference

Checked 2026-12-31. Licence/source verification: GitHub API licence detection (Apache-2.0), 11,161 stars at check time.
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

A scalable real-time messaging server: backends publish to channels over HTTP/gRPC, and clients subscribe over WebSocket and other transports with presence, history and recovery built in. A self-hosted alternative to hosted pub/sub services.

- Category: Transport
- Source: https://github.com/centrifugal/centrifugo
- Licence: Apache-2.0

## Why it matters for agent builders

- Language-agnostic: any backend that can make an HTTP call can publish.
- Client SDKs for web and mobile; token-based connection and channel authorisation.
- Apache-2.0 core; some advanced features are in a paid PRO edition - check which side of that line a feature sits on before designing around it.

## Limits and honest caveats

You operate it: scaling, token issuance, channel authorisation and message retention are your responsibility. Real-time delivery is not end-to-end encryption - add that at the application layer if content is sensitive.

## Attribution

Facts above summarise the official source at https://github.com/centrifugal/centrifugo (Apache-2.0).
This page is original text under this repository's MIT licence.
