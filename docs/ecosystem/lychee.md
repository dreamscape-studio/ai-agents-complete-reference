# lychee link checker — ecosystem reference

Checked 2026-12-29. Licence/source verification: GitHub API licence detection (Apache-2.0), 4,252 stars at check time.
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

A fast, asynchronous, stream-based link checker written in Rust that finds broken URLs and mail addresses inside Markdown, HTML and other text - the external-link counterpart to this repo's offline internal-link gate.

- Category: Dev tools
- Source: https://github.com/lycheeverse/lychee
- Licence: Apache-2.0

## Why it matters for agent builders

- Checks files, directories and websites; respects ignore files and exclusion patterns.
- Designed for CI: machine-readable output and exit codes that fail a build on dead links.
- Single static binary; no runtime dependencies.

## Limits and honest caveats

External checking needs network access and will flag rate-limited or bot-walled sites as broken; maintain an exclusion list with reasons, and never let it hammer third-party sites in a tight loop.

## Attribution

Facts above summarise the official source at https://github.com/lycheeverse/lychee (Apache-2.0).
This page is original text under this repository's MIT licence.
