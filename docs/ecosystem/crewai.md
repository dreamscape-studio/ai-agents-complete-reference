# CrewAI multi-agent framework (CrewAI, Inc.) — ecosystem reference

Checked 2027-01-02 against official/public sources. Licence/source verification: MIT. Original summary; no upstream code copied. Product names belong to their owners; no affiliation or endorsement is implied.

## What it is

CrewAI is an MIT-licensed Python framework for building teams of AI agents: Crews assign roles, goals and tasks to collaborating agents, and Flows add event-driven control around them. The framework is free to run on your own infrastructure with your own model keys; CrewAI AMP is the commercial platform on top, with a free Basic tier capped at 50 workflow executions a month and custom-priced Enterprise. Checked 2027-01-02; unconfirmed claims are marked NOT VERIFIED.

- Category: Agent frameworks
- Source: https://github.com/crewAIInc/crewAI
- Licence: MIT

## Why it matters for agent builders

- A documented reference point when choosing between hosted, self-hosted and framework routes.
- Patterns for approval gates, cost ceilings and export paths that transfer to other agents.
- Comparison material against the other references in this repository.

## Limits and honest caveats

- Approval caution: crews can call tools and APIs autonomously — gate anything that sends, pays or deletes behind human-in-the-loop approval
- It is a developer framework: you write and maintain Python code; there is no consumer assistant app
- AMP pricing cliff: Basic stops at 50 executions/month and the next step is a custom Enterprise contract, with no published mid-tier
- Anonymous usage telemetry is collected by default in the framework; review and disable it if your policy requires
- Python version window: 3.10 or newer and below 3.14, so very new Python releases may not work yet (checked 2027-01-02)

Feature claims are documented claims from official sources, not verified against a running deployment here. Re-check pricing and limits at adoption time.

## Attribution

Facts above summarise the official sources linked in [agents/crewai/sources.md](../../agents/crewai/sources.md).
This page is original text under this repository's MIT licence.
