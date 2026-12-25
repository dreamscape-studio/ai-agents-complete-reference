# OpenClaw troubleshooting

[OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

Symptom-first repair guides for channels, schedules, costs, skills and backups.

- [Channel went silent](channel-silent.md)
- [Schedules not running](schedules-not-running.md)
- [Gateway unreachable remotely](gateway-unreachable-remote.md)
- [Agent forgets or contradicts facts](agent-forgets-facts.md)
- [Model cost spike](cost-spike.md)
- [Skill misbehaves after update](skill-misbehaves.md)
- [Group boundary breach](group-boundary-breach.md)
- [Backup verification fails](backup-verification-fails.md)
- [Local model too slow or truncating](local-model-too-slow.md)
- [Unknown sender activity](unknown-sender-activity.md)

## Expansion — 8 more (total 18)

Added 2026-12-25: 8 further original entries, each with when-to-use, inputs, steps, an approval gate, evidence of done, and limits marked NOT VERIFIED where unconfirmed.

- [Troubleshooting: reverse proxy and TLS decision](troubleshooting-reverse-proxy-decision.md) — Publishing the dashboard through a proxy with tls, or not at all.
- [Troubleshooting: firewall rule review for the Gateway](troubleshooting-firewall-rule-review.md) — Justifying every open port that reaches the host.
- [Troubleshooting: update window planning](troubleshooting-update-window-planning.md) — Updating in a present window with rollback ready.
- [Troubleshooting: version pinning and rollback](troubleshooting-version-pinning-rollback.md) — Pinning a known-good version and proving rollback works.
- [Troubleshooting: threat model for your Gateway](troubleshooting-threat-model-gateway.md) — Naming attackers, assets, and blast radius for your setup.
- [Troubleshooting: least-privilege tool grants](troubleshooting-least-privilege-tools.md) — Granting each agent only the tools its role needs.
- [Troubleshooting: dedicated user account for the Gateway](troubleshooting-dedicated-user-account.md) — Running the service as its own os user with narrow file access.
- [Troubleshooting: Gateway bind address audit](troubleshooting-gateway-bind-audit.md) — Proving the gateway listens only where you intend.
