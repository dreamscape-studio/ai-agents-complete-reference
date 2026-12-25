# Pally skill pack

[All packs](../README.md) | [Repository home](../../README.md) | [Pally reference](../../agents/pally/README.md)

Install all 81 Pally skills from this repository with one command:

```bash
python3 tools/agentref.py install pally --target ./agent-skills
```

Or fetch and install without cloning first:

```bash
curl -fsSL https://raw.githubusercontent.com/dreamscape-studio/ai-agents-complete-reference/main/tools/agentref.py -o agentref.py
python3 agentref.py install pally --target ./agent-skills --remote
```

Skills: appointment-booking, approval-gate-design, automation-design, bank-read-only-review, bank-read-only-review-skill, calendar-briefing, call-to-change-booking, channel-selection, cloud-mac-decision, cloud-mac-decision-skill, cloud-mac-terminal, cloud-mac-terminal-skill, cloud-mac-website-tasks, cloud-mac-website-tasks-skill, connection-register, connection-register-skill, cost-and-limit-tracking, custom-integration-scoping, custom-integration-scoping-skill, delivery-follow-up, direct-vs-agent-price, drive-doc-search, drive-doc-search-skill, email-triage, escalation-rules, event-triggered-alerts, exit-and-export, follow-up-automation, follow-up-automation-skill, github-digest, github-digest-skill, group-plan-coordination, group-plan-coordination-skill, hotel-booking-research, imessage-catch-up, important-message-alerts, incident-response, jira-digest, jira-digest-skill, linear-issue-brief, linear-issue-brief-skill, mcp-integration-planning, mcp-integration-planning-skill, meeting-prep, memory-hygiene, merchant-dispute-evidence, merchant-fee-check, morning-brief-design, notion-capture, notion-capture-skill, outbound-call-scripting, people-memory, preference-memory, price-comparison, privacy-opt-out-check, privacy-opt-out-skill, prompt-injection-defence, purchase-approval, quiet-hours, rcs-fallback-planning, refund-chasing, reminder-design, restaurant-booking, saved-login-website-skill, saved-login-website-tasks, sheets-summary, sheets-summary-skill, slack-digest, slack-digest-skill, subscription-cancellation-chase, task-capture, telegram-delegation, ticket-booking, todoist-review, todoist-review-skill, travel-booking-research, trusted-pals-coordination, trusted-pals-coordination-skill, web-research, weekly-accountability, whatsapp-catch-up.

Unofficial community pack, MIT licensed. Checked 2026-12-25; pricing and limits live in the [reference](../../agents/pally/pricing-and-limits.md), with NOT VERIFIED marked where unconfirmed.
