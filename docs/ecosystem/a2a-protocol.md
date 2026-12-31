# A2A (Agent2Agent) protocol — ecosystem reference

Checked 2026-12-31. Licence/source verification: GitHub API licence detection (Apache-2.0), 27,139 stars at check time.
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

An open protocol for communication and interoperability between opaque agentic applications: agents expose an Agent Card describing skills and endpoints, and clients delegate tasks to them over JSON-RPC/HTTP without seeing their internals.

- Category: Protocols
- Source: https://github.com/a2aproject/A2A
- Licence: Apache-2.0

## Why it matters for agent builders

- Agent Cards advertise identity, skills, input/output modes and authentication schemes.
- Task lifecycle with states, streaming updates and push notifications for long-running work.
- Complements MCP: MCP connects an agent to tools and data; A2A connects agents to other agents.

## Limits and honest caveats

A protocol is not a product: you still run, host, authenticate and pay for the agents on both ends. Treat remote Agent Cards as untrusted input and pin the spec version you implement against.

## Attribution

Facts above summarise the official source at https://github.com/a2aproject/A2A (Apache-2.0).
This page is original text under this repository's MIT licence.
