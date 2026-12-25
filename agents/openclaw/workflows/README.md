# OpenClaw — Workflows

[OpenClaw overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins.

15 original workflows entries for OpenClaw, each with when-to-use, inputs, steps, an approval gate, evidence of done, and limits marked NOT VERIFIED where unconfirmed. Count: 15.

- [Workflow: Gateway host placement](workflows-gateway-host-placement.md) — Choosing where the self-hosted gateway runs and who can reach it.
- [Workflow: Web Control UI access control](workflows-control-ui-access.md) — Reaching the dashboard without exposing it beyond a trusted network.
- [Workflow: terminal operator session discipline](workflows-terminal-operator-session.md) — Using the terminal interface for operator work with a paper trail.
- [Workflow: multi-agent role separation](workflows-multi-agent-roles.md) — Splitting work across agents with distinct tools and workspaces.
- [Workflow: browser profile isolation per agent](workflows-browser-profile-isolation.md) — Keeping browser sessions and cookies separate by agent purpose.
- [Workflow: shell execution guardrails](workflows-shell-command-guardrails.md) — Deciding which commands run freely, ask first, or never run.
- [Workflow: web search source rules](workflows-web-search-source-rules.md) — Ranking sources the agent may trust for operator decisions.
- [Workflow: third-party skill vetting before install](workflows-skill-install-vetting.md) — Reading a skill's code and permissions before it runs on your host.
- [Workflow: plugin permission review](workflows-plugin-permission-review.md) — Checking what a plugin can read, write, and send.
- [Workflow: workspace memory file curation](workflows-workspace-memory-curation.md) — Keeping memory files accurate, deduplicated, and reviewable.
- [Workflow: scheduled background operation](workflows-scheduled-background-jobs.md) — Recurring checks that run through the gateway while you are away.
- [Workflow: iPhone or iPad pairing scope](workflows-iphone-pairing.md) — Pairing a device for notifications or control with narrow scope.
- [Workflow: model provider sign-in and API keys](workflows-model-provider-keys.md) — Choosing provider sign-in, api keys, or cli login reuse.
- [Workflow: local model routing for private tasks](workflows-local-model-routing.md) — Running a local model for tasks that must not leave the host.
- [Workflow: Docker install path upkeep](workflows-docker-install-path.md) — Running openclaw in docker with volumes and updates planned.
