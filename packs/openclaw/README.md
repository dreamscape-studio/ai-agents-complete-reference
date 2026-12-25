# OpenClaw skill pack

[All packs](../README.md) | [Repository home](../../README.md) | [OpenClaw reference](../../agents/openclaw/README.md)

Install all 80 OpenClaw skills from this repository with one command:

```bash
python3 tools/agentref.py install openclaw --target ./agent-skills
```

Or fetch and install without cloning first:

```bash
curl -fsSL https://raw.githubusercontent.com/dreamscape-studio/ai-agents-complete-reference/main/tools/agentref.py -o agentref.py
python3 agentref.py install openclaw --target ./agent-skills --remote
```

Skills: api-usage-review, api-usage-review-skill, backup-manifest-design, backup-scope-definition, browser-profile-isolation, channel-allowlist-design, channel-failure-fallback, channel-routing-rules, clawhub-listing-evaluation, clawhub-listing-evaluation-skill, config-snapshot-before-upgrade, context-budget-management, cost-ceiling-routing, dedicated-user-account, dedicated-user-account-skill, disaster-recovery-runbook, discord-channel-setup, export-and-exit-plan, fallback-model-chain, firewall-rule-review, firewall-rule-review-skill, gateway-bind-address-audit, gateway-bind-audit-skill, gateway-host-sizing, group-chat-boundary, health-check-interpretation, host-replacement-migration-skill, hosted-vs-local-routing, household-member-onboarding-skill, imessage-channel-considerations, incident-first-hour-skill, incident-response-first-hour, install-path-choice, least-privilege-tools, least-privilege-tools-skill, local-model-sizing, log-review-routine, log-review-routine-skill, matrix-channel-setup, memory-file-curation, model-change-evaluation, model-provider-selection, multi-agent-role-design, multi-user-separation, plugin-risk-review, prompt-injection-triage, prompt-injection-triage-skill, restore-drill, reverse-proxy-decision, reverse-proxy-decision-skill, schedule-design, schedule-overlap-audit-skill, scheduled-checkin-rules, secret-storage-hygiene, secret-storage-hygiene-skill, shell-execution-guardrails, signal-channel-setup, skill-code-reading, skill-permission-review, skill-removal-and-cleanup, skill-sandbox-trial, skill-source-vetting, skill-update-review, skill-update-review-skill, slack-channel-setup, teams-channel-setup, telegram-channel-setup, threat-model-gateway-skill, threat-model-your-gateway, tls-and-remote-access, travel-mode-operator-skill, untrusted-content-quarantine, untrusted-content-quarantine-skill, update-window-planning, update-window-planning-skill, version-pinning-and-rollback, version-pinning-rollback-skill, whatsapp-channel-setup, workspace-layout, workspace-versioning.

Unofficial community pack, MIT licensed. Checked 2026-12-25; pricing and limits live in the [reference](../../agents/openclaw/pricing-and-limits.md), with NOT VERIFIED marked where unconfirmed.
