---
license: Apache-2.0
name: mcp-connector-builder
description: "Build an MCP server or agent connector: few clear tools, strict input schemas, understandable errors, and tests proving each tool before wiring it in."
---

# MCP Connector Builder

Original wording of an idea adopted from anthropics/skills (mcp-builder) (Apache-2.0): https://github.com/anthropics/skills
No third-party text copied; attribution kept per licence.

## When to use
Build an MCP server or agent connector: few clear tools, strict input schemas, understandable errors, and tests proving each tool before wiring it in.

## Steps
1. Define tools from user tasks, not the whole service API; one tool per understandable action.
2. Write a strict input schema per tool: types, bounds, safe defaults.
3. Make errors actionable: what failed, why, and the next step.
4. Test each tool locally with valid, invalid, and boundary inputs before live wiring.
5. Document permissions and secrets: what it reads and writes, and where keys live.

## Output
A connector with tested tools and permission docs.

## Limits
- Never expose a write tool without confirmation, and never put a key in code or logs.
- Source and licence: anthropics/skills (mcp-builder) — Apache-2.0 — https://github.com/anthropics/skills (idea adopted, wording original).
