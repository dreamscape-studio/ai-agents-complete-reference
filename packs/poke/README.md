# Poke skill pack

[All packs](../README.md) | [Repository home](../../README.md) | [Poke reference](../../agents/poke/README.md)

Install all 80 Poke skills from this repository with one command:

```bash
python3 tools/agentref.py install poke --target ./agent-skills
```

Or fetch and install without cloning first:

```bash
curl -fsSL https://raw.githubusercontent.com/dreamscape-studio/ai-agents-complete-reference/main/tools/agentref.py -o agentref.py
python3 agentref.py install poke --target ./agent-skills --remote
```

Skills: account-connection-sequencing, approval-reply-protocol, attachment-summary-requests, attachment-triage-by-deadline, automation-pause-and-resume, background-automation-budgeting, buffer-time-planning, calendar-change-alerts, calendar-conflict-watch, calendar-invite-forensics, channel-fallback-planning, chase-escalation-ladder, confirmation-number-capture, confirmation-readback, deadline-extraction-from-email, digest-frequency-tuning, digest-section-design, duplicate-alert-detection, email-thread-summarisation-depth, errand-cost-approval, errand-fallback-planning, escalation-phrasing, exit-and-revocation, focus-block-protection, focus-time-negotiation, follow-up-chase-cadence, forwarded-message-triage, human-errand-briefing, inbox-sender-audit, inbox-watch-recipe, inbox-zero-weekly-sweep, invite-triage, kitchen-integration-scoping, link-and-evidence-verification, mcp-tool-boundaries, meeting-decline-with-alternative, meeting-prep-brief, memory-correction-routine, memory-export-habit, newsletter-digest-design, no-checkout-handoff, one-message-delegation, order-errand-limits, pdf-table-extraction-requests, people-and-context-notes, phone-call-errand-spec, plan-tier-fit-check, preference-statement-writing, privacy-boundary-setting, proactive-message-wording, proactive-noise-audit, proactive-trigger-design, project-context-briefs, quiet-hours-design, receipt-and-confirmation-filing, recipe-failure-alerts, recipe-scope-writing, recipe-trigger-wording, recurring-chase-suppression, recurring-event-audit, reference-code-readback, reply-draft-review, reschedule-negotiation-drafts, reservation-errand-spec, ride-errand-coordination, sender-impersonation-spotting, sender-priority-rules, sensitive-topic-exclusions, short-answer-requests, standing-rule-conflict-resolution, standing-rules-maintenance, texting-brief-craft, thread-context-handoff, timezone-safe-scheduling, travel-day-reminders, travel-document-readiness, ultra-credit-tracking, watch-only-reporting, weekly-promise-review, workload-signal-reporting.

Unofficial community pack, MIT licensed. Checked 2026-12-25; pricing and limits live in the [reference](../../agents/poke/pricing-and-limits.md), with NOT VERIFIED marked where unconfirmed.
