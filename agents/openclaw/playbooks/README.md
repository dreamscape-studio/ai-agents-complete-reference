# OpenClaw playbooks

[OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

Phased operator playbooks with checkpoints for installs, channels, skills and incidents.

- [Safe first install](safe-first-install.md)
- [Harden for remote access](harden-for-remote-access.md)
- [Add a channel safely](add-a-channel.md)
- [Adopt a skill safely](adopt-a-skill.md)
- [Monthly operator rhythm](monthly-operator-rhythm.md)
- [Update safely](update-safely.md)
- [Respond to suspected injection](respond-to-injection.md)
- [Migrate to a new host](migrate-host.md)
- [Split one agent into bounded roles](split-agents.md)
- [Decommission cleanly](decommission-cleanly.md)

## Expansion — 8 more (total 18)

Added 2026-12-25: 8 further original entries, each with when-to-use, inputs, steps, an approval gate, evidence of done, and limits marked NOT VERIFIED where unconfirmed.

- [Playbook: cost ceiling routing across models](playbooks-cost-ceiling-routing.md) — Routing cheap tasks to cheap or local models under a ceiling.
- [Playbook: fallback model chain design](playbooks-fallback-model-chain.md) — What happens when the primary model or provider fails.
- [Playbook: context budget management](playbooks-context-budget.md) — Keeping long sessions useful without runaway token cost.
- [Playbook: API usage and cost anomaly review](playbooks-api-usage-review.md) — Finding the task or schedule behind a cost spike.
- [Playbook: prompt injection triage in mail and pages](playbooks-prompt-injection-triage.md) — Handling instructions hidden in email, webpages, and messages.
- [Playbook: untrusted content quarantine](playbooks-untrusted-content-quarantine.md) — Isolating forwarded or pasted content before the agent acts on it.
- [Playbook: secret storage hygiene](playbooks-secret-storage-hygiene.md) — Keeping keys and tokens out of chat, files, and logs.
- [Playbook: reverse proxy and TLS decision](playbooks-reverse-proxy-decision.md) — Publishing the dashboard through a proxy with tls, or not at all.
