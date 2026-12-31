# AG-UI (Agent-User Interaction) protocol — ecosystem reference

Checked 2026-12-31. Licence/source verification: GitHub API licence detection (MIT), 24,129 stars at check time.
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

An event-based protocol between an agent backend and a frontend application: the agent streams typed events (text, tool calls, state snapshots and deltas, lifecycle) so any UI can render agent work live.

- Category: Protocols
- Source: https://github.com/ag-ui-protocol/ag-ui
- Licence: MIT

## Why it matters for agent builders

- Standard event stream for messages, tool calls, state synchronisation and human-in-the-loop interrupts.
- Framework-agnostic: the same agent can drive web, mobile or desktop frontends.
- Pairs with A2A (agent to agent) and MCP (agent to tools) as the third, user-facing leg.

## Limits and honest caveats

Adopting it means implementing the event contract on both sides; partial implementations break state sync silently. Version the event schema with your frontend releases.

## Attribution

Facts above summarise the official source at https://github.com/ag-ui-protocol/ag-ui (MIT).
This page is original text under this repository's MIT licence.
