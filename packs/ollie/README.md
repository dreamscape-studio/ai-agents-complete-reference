# Ollie skill pack

[All packs](../README.md) | [Repository home](../../README.md) | [Ollie reference](../../agents/ollie/README.md)

Install all 80 Ollie skills from this repository with one command:

```bash
python3 tools/agentref.py install ollie --target ./agent-skills
```

Or fetch and install without cloning first:

```bash
curl -fsSL https://raw.githubusercontent.com/dreamscape-studio/ai-agents-complete-reference/main/tools/agentref.py -o agentref.py
python3 agentref.py install ollie --target ./agent-skills --remote
```

Skills: access-revocation, accuracy-spot-checking, approval-gate-design, archive-retention, briefing-cadence-design, briefing-rebuild-skill, briefing-reconstruction, calendar-access-revocation-skill, calendar-source-audit, caregiver-slice-skill, channel-fallback-planning, child-school-info-hygiene, conflict-warning-redesign, conflict-warnings-skill, contact-and-thread-mapping, cost-model-comparison, daily-allowance-design-skill, data-export-request, deadline-alert-redesign, deletion-request-tracking, draft-reply-governance, email-access-revocation-skill, email-alert-mapping, escalation-rules, exit-plan-design, export-completeness-audit, export-file-organization, export-redaction, family-adoption-planning, family-memory-schools-skill, family-workflow-inventory, flyer-to-event-workflow, forwarded-email-triage, grocery-list-migration, grocery-list-routine-skill, guest-caregiver-access, historical-claim-verification, household-knowledge-base, household-memory-audit, household-routines-skill, inbox-rule-rebuilding, lessons-learned-capture, lock-in-audit, low-tech-fallbacks, meal-plan-preservation, meal-plan-routine-skill, message-metering-analysis, message-metering-lesson-skill, migration-communication, notification-fatigue-audit, ollie-for-meals-app-skill, paper-briefing-system, parallel-run-management, parallel-run-skill, partner-permissions, pdf-event-intake-skill, pdf-to-event-workflow, post-migration-review, privacy-policy-review, quiet-hours-design, refund-partial-month-skill, reminder-rule-extraction, replacement-requirements, replacement-shortlisting, replacement-trial-design, replacement-trial-skill, rollback-planning, routine-documentation, school-routine-capture, shared-calendar-hygiene, shared-thread-governance, shutdown-notice-triage, source-archiving, subscription-refund-check, terms-scope-review, text-channels-skill, text-export-capture-skill, top-up-pricing-skill, us-canada-scope-skill, vendor-continuity-assessment.

Unofficial community pack, MIT licensed. Checked 2026-12-25; pricing and limits live in the [reference](../../agents/ollie/pricing-and-limits.md), with NOT VERIFIED marked where unconfirmed.
