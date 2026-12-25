# OpenClaw — Security Audits

[OpenClaw overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins.

10 original security audits entries for OpenClaw, each with when-to-use, inputs, steps, an approval gate, evidence of done, and limits marked NOT VERIFIED where unconfirmed. Count: 10.

- [Security audit: decommissioning a Gateway cleanly](security-audits-decommission-cleanly.md) — Revoking tokens, exporting state, and wiping the host.
- [Security audit: Gateway host placement](security-audits-gateway-host-placement.md) — Choosing where the self-hosted gateway runs and who can reach it.
- [Security audit: Web Control UI access control](security-audits-control-ui-access.md) — Reaching the dashboard without exposing it beyond a trusted network.
- [Security audit: terminal operator session discipline](security-audits-terminal-operator-session.md) — Using the terminal interface for operator work with a paper trail.
- [Security audit: multi-agent role separation](security-audits-multi-agent-roles.md) — Splitting work across agents with distinct tools and workspaces.
- [Security audit: browser profile isolation per agent](security-audits-browser-profile-isolation.md) — Keeping browser sessions and cookies separate by agent purpose.
- [Security audit: shell execution guardrails](security-audits-shell-command-guardrails.md) — Deciding which commands run freely, ask first, or never run.
- [Security audit: web search source rules](security-audits-web-search-source-rules.md) — Ranking sources the agent may trust for operator decisions.
- [Security audit: third-party skill vetting before install](security-audits-skill-install-vetting.md) — Reading a skill's code and permissions before it runs on your host.
- [Security audit: plugin permission review](security-audits-plugin-permission-review.md) — Checking what a plugin can read, write, and send.
