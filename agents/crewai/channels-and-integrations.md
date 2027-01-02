# CrewAI — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-02. Not affiliated with CrewAI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Open-source Python framework for multi-agent systems: role-based Crews of agents plus event-driven Flows, with the commercial CrewAI AMP platform for deployment and governance. Official links are in [sources.md](sources.md).

## Documented surface

- Crews: role-based agent teams with goals, backstories and delegated tasks
- Flows: event-driven workflows with explicit control flow around crews
- Tools and integrations: built-in and custom tools, including MCP client support
- Memory: short-term, long-term and entity memory across runs
- Knowledge sources: files and documents grounded into agent context
- Human-in-the-loop input and guardrails on task outputs
- Model choice: hosted providers or local models through LiteLLM-compatible routes
- CrewAI AMP Studio: visual builder, tracing and deployment for crews and flows
- AMP governance: SSO, RBAC, PII redaction and policies on Enterprise
- Export as MCP server from the AMP platform

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for CrewAI; confirm on official pages before relying on it.
- Keep an export of your data outside CrewAI so leaving stays possible.
