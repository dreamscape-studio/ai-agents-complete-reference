# Orca agent IDE (Stably AI) — ecosystem reference

Checked 2026-12-29. Licence/source verification: GitHub API search and licence detection (MIT), 220,778 stars at check time.
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

An agent development environment for supervising a fleet of CLI coding agents in parallel: every task gets its own git worktree, with one window for status, terminals and diff review across desktop, mobile and remote hosts.

- Category: Agent harnesses
- Source: https://github.com/stablyai/orca
- Licence: MIT

## Why it matters for agent builders

- Worktree isolation lets several agents modify one repository without colliding.
- Orchestration layer: a coordinator splits work, dispatches workers and collects results through decision gates.
- Bring your own agent subscriptions and keys; Orca ships no model and sells no tokens.

## Limits and honest caveats

Parallelism produces code faster than you can review it - review capacity, not agent count, is the bottleneck. Check default permission settings before first use, and respect each wrapped agent's own terms of service.

## Attribution

Facts above summarise the official source at https://github.com/stablyai/orca (MIT).
This page is original text under this repository's MIT licence.
