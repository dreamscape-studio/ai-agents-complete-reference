# OpenClaw — Migration Guides

[OpenClaw overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins.

8 original migration guides entries for OpenClaw, each with when-to-use, inputs, steps, an approval gate, evidence of done, and limits marked NOT VERIFIED where unconfirmed. Count: 8.

- [Migration guide: context budget management](migration-guides-context-budget.md) — Keeping long sessions useful without runaway token cost.
- [Migration guide: API usage and cost anomaly review](migration-guides-api-usage-review.md) — Finding the task or schedule behind a cost spike.
- [Migration guide: prompt injection triage in mail and pages](migration-guides-prompt-injection-triage.md) — Handling instructions hidden in email, webpages, and messages.
- [Migration guide: untrusted content quarantine](migration-guides-untrusted-content-quarantine.md) — Isolating forwarded or pasted content before the agent acts on it.
- [Migration guide: secret storage hygiene](migration-guides-secret-storage-hygiene.md) — Keeping keys and tokens out of chat, files, and logs.
- [Migration guide: reverse proxy and TLS decision](migration-guides-reverse-proxy-decision.md) — Publishing the dashboard through a proxy with tls, or not at all.
- [Migration guide: firewall rule review for the Gateway](migration-guides-firewall-rule-review.md) — Justifying every open port that reaches the host.
- [Migration guide: update window planning](migration-guides-update-window-planning.md) — Updating in a present window with rollback ready.
