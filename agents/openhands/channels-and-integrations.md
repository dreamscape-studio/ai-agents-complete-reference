# OpenHands — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-02. Not affiliated with OpenHands or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Open-source platform for AI coding agents: run an autonomous software-development agent in a sandboxed workspace locally, self-hosted, or in OpenHands Cloud, with your own model keys. Official links are in [sources.md](sources.md).

## Documented surface

- Autonomous coding agent: edits files, runs shell commands and tests inside a sandboxed workspace
- Issue-to-pull-request flow: label an issue and review the resulting pull request
- Agent Canvas: self-hosted workspace to start conversations and manage automations
- Bring your own model: hosted providers or local models through LiteLLM-compatible routes
- OpenHands Cloud: hosted sandboxes with GitHub, GitLab, Bitbucket and Slack integrations
- Software Agent SDK: build and embed your own agents on the same engine (MIT)
- Scheduled and event-driven automations for recurring engineering tasks
- Microagents and repository instructions to steer behaviour per project
- Teams/Enterprise: roles, SSO, budgets and service accounts on your infrastructure
- REST API and webhooks for integrating agent runs into your own tooling

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for OpenHands; confirm on official pages before relying on it.
- Keep an export of your data outside OpenHands so leaving stays possible.
