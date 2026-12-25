# OpenClaw skills

[OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

Original operator skills for self-hosting, hardening, backups, model routing, chat-channel setup and skill vetting.

- [Size the Gateway host](gateway-host-sizing/SKILL.md)
- [Choose an install path: Docker, Nix, npm or native](install-path-choice/SKILL.md)
- [Run OpenClaw under a dedicated OS account](dedicated-user-account/SKILL.md)
- [Lay out the workspace so memory stays findable](workspace-layout/SKILL.md)
- [Audit what address the Gateway listens on](gateway-bind-address-audit/SKILL.md)
- [Decide on a reverse proxy for remote access](reverse-proxy-decision/SKILL.md)
- [TLS and remote-access hygiene](tls-and-remote-access/SKILL.md)
- [Review host firewall rules for the Gateway](firewall-rule-review/SKILL.md)
- [Plan update windows for a fast-moving project](update-window-planning/SKILL.md)
- [Pin versions and rehearse rollback](version-pinning-and-rollback/SKILL.md)
- [Threat-model your own Gateway](threat-model-your-gateway/SKILL.md)
- [Apply least privilege to agent tools](least-privilege-tools/SKILL.md)
- [Guardrails for shell execution](shell-execution-guardrails/SKILL.md)
- [Isolate the agent's browser profile](browser-profile-isolation/SKILL.md)
- [Triage suspected prompt injection](prompt-injection-triage/SKILL.md)
- [Quarantine untrusted content](untrusted-content-quarantine/SKILL.md)
- [Secret-storage hygiene without sharing secrets](secret-storage-hygiene/SKILL.md)
- [Design channel allowlists](channel-allowlist-design/SKILL.md)
- [Set the group-chat boundary](group-chat-boundary/SKILL.md)
- [Separate mutually untrusted users properly](multi-user-separation/SKILL.md)
- [Define backup scope before choosing tools](backup-scope-definition/SKILL.md)
- [Design a backup manifest you can verify](backup-manifest-design/SKILL.md)
- [Run a restore drill on spare ground](restore-drill/SKILL.md)
- [Snapshot config before every upgrade](config-snapshot-before-upgrade/SKILL.md)
- [Version the workspace like it matters](workspace-versioning/SKILL.md)
- [Curate local memory files](memory-file-curation/SKILL.md)
- [Write the disaster-recovery runbook](disaster-recovery-runbook/SKILL.md)
- [Plan export and exit while things are calm](export-and-exit-plan/SKILL.md)
- [Select a model provider deliberately](model-provider-selection/SKILL.md)
- [Size a local model to the host](local-model-sizing/SKILL.md)
- [Route tasks between hosted and local models](hosted-vs-local-routing/SKILL.md)
- [Route by cost ceiling](cost-ceiling-routing/SKILL.md)
- [Build a fallback model chain](fallback-model-chain/SKILL.md)
- [Manage context budget across long tasks](context-budget-management/SKILL.md)
- [Evaluate a model change before switching](model-change-evaluation/SKILL.md)
- [Review model usage and bills](api-usage-review/SKILL.md)
- [Set up the Telegram channel safely](telegram-channel-setup/SKILL.md)
- [Set up the WhatsApp channel safely](whatsapp-channel-setup/SKILL.md)
- [Set up the Discord channel safely](discord-channel-setup/SKILL.md)
- [Set up the Slack channel safely](slack-channel-setup/SKILL.md)
- [Set up the Signal channel safely](signal-channel-setup/SKILL.md)
- [Set up the Matrix channel safely](matrix-channel-setup/SKILL.md)
- [Set up the Microsoft Teams channel safely](teams-channel-setup/SKILL.md)
- [Weigh iMessage channel considerations](imessage-channel-considerations/SKILL.md)
- [Write channel routing rules](channel-routing-rules/SKILL.md)
- [Plan channel failure fallback](channel-failure-fallback/SKILL.md)
- [Vet a skill's source before installing](skill-source-vetting/SKILL.md)
- [Review what a skill asks to access](skill-permission-review/SKILL.md)
- [Read skill code before it runs](skill-code-reading/SKILL.md)
- [Trial a skill in a sandbox first](skill-sandbox-trial/SKILL.md)
- [Review plugin risk separately from skills](plugin-risk-review/SKILL.md)
- [Evaluate a ClawHub listing critically](clawhub-listing-evaluation/SKILL.md)
- [Review skill updates like new installs](skill-update-review/SKILL.md)
- [Remove a skill and clean up after it](skill-removal-and-cleanup/SKILL.md)
- [Design schedules that respect reality](schedule-design/SKILL.md)
- [Write scheduled check-in rules](scheduled-checkin-rules/SKILL.md)
- [Build a log-review routine](log-review-routine/SKILL.md)
- [Interpret health checks and doctor output](health-check-interpretation/SKILL.md)
- [Design roles for multiple agents](multi-agent-role-design/SKILL.md)
- [Run the first hour of an incident](incident-response-first-hour/SKILL.md)

## Expansion — 20 more (total 80)

Added 2026-12-25: 20 further original entries, each with when-to-use, inputs, steps, an approval gate, evidence of done, and limits marked NOT VERIFIED where unconfirmed.

- [Skill: API usage and cost anomaly review](api-usage-review-skill/SKILL.md) — Finding the task or schedule behind a cost spike.
- [Skill: prompt injection triage in mail and pages](prompt-injection-triage-skill/SKILL.md) — Handling instructions hidden in email, webpages, and messages.
- [Skill: untrusted content quarantine](untrusted-content-quarantine-skill/SKILL.md) — Isolating forwarded or pasted content before the agent acts on it.
- [Skill: secret storage hygiene](secret-storage-hygiene-skill/SKILL.md) — Keeping keys and tokens out of chat, files, and logs.
- [Skill: reverse proxy and TLS decision](reverse-proxy-decision-skill/SKILL.md) — Publishing the dashboard through a proxy with tls, or not at all.
- [Skill: firewall rule review for the Gateway](firewall-rule-review-skill/SKILL.md) — Justifying every open port that reaches the host.
- [Skill: update window planning](update-window-planning-skill/SKILL.md) — Updating in a present window with rollback ready.
- [Skill: version pinning and rollback](version-pinning-rollback-skill/SKILL.md) — Pinning a known-good version and proving rollback works.
- [Skill: threat model for your Gateway](threat-model-gateway-skill/SKILL.md) — Naming attackers, assets, and blast radius for your setup.
- [Skill: least-privilege tool grants](least-privilege-tools-skill/SKILL.md) — Granting each agent only the tools its role needs.
- [Skill: dedicated user account for the Gateway](dedicated-user-account-skill/SKILL.md) — Running the service as its own os user with narrow file access.
- [Skill: Gateway bind address audit](gateway-bind-audit-skill/SKILL.md) — Proving the gateway listens only where you intend.
- [Skill: log review routine](log-review-routine-skill/SKILL.md) — Reading gateway logs for anomalies on a schedule.
- [Skill: schedule overlap and quiet-hours audit](schedule-overlap-audit-skill/SKILL.md) — Finding colliding jobs and night-time noise.
- [Skill: skill update review before accepting](skill-update-review-skill/SKILL.md) — Diffing a skill update before it runs with old permissions.
- [Skill: ClawHub listing evaluation](clawhub-listing-evaluation-skill/SKILL.md) — Judging a marketplace listing before downloading anything.
- [Skill: incident response first hour](incident-first-hour-skill/SKILL.md) — Containing a compromised or misbehaving agent.
- [Skill: host replacement migration](host-replacement-migration-skill/SKILL.md) — Moving the gateway to new hardware without losing state.
- [Skill: travel mode operator settings](travel-mode-operator-skill/SKILL.md) — Running the gateway unattended while you travel.
- [Skill: new household member onboarding](household-member-onboarding-skill/SKILL.md) — Giving a family member bounded access to a shared agent.
