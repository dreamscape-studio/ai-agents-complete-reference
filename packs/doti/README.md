# Doti skill pack

[All packs](../README.md) | [Repository home](../../README.md) | [Doti reference](../../agents/doti/README.md)

Install all 80 Doti skills from this repository with one command:

```bash
python3 tools/agentref.py install doti --target ./agent-skills
```

Or fetch and install without cloning first:

```bash
curl -fsSL https://raw.githubusercontent.com/dreamscape-studio/ai-agents-complete-reference/main/tools/agentref.py -o agentref.py
python3 agentref.py install doti --target ./agent-skills --remote
```

Skills: account-connection-audit, app-versus-text-choice, appointment-watch, appointment-watch-review-routine, background-handoff, booking-preparation, bookings-purchases-optimisation-routine, calendar-conflict-audit, calendar-slot-finding, channel-choice, completion-report-review, confirmation-gate-design, cost-value-review, disconnect-and-delete, disconnect-delete-exit-routine, doc-summary-texting, draft-reply-review, drive-file-finding, duplicate-action-check, duplicate-retry-archiving-routine, errand-batching, event-planning-support, fax-and-document-sending, fax-documents-onboarding-routine, fine-print-reading, follow-up-texting, gift-research, github-issue-summary, github-linear-quality-gate-routine, granola-meeting-notes, granola-notes-handoff-routine, home-maintenance-planning, household-sharing-safeguard-routine, inbox-triage, ios-app-planning-routine, irreversible-action-review, irreversible-actions-triage-routine, line-channel-recovery-routine, linear-issue-briefing, local-services-research, meal-week-planning, meeting-prep-brief, memory-correction, microsoft-yahoo-mail-audit-routine, news-briefing-routine, outlook-yahoo-mail-bridging, people-context-notes, phone-number-hygiene, phone-number-reporting-routine, preference-teaching, price-watch-texting, pricing-value-verification-routine, product-comparison-research, product-research-escalation-routine, project-continuity, purchase-approval-gate, quiet-reporting-rules, reservation-management, routine-design, sheet-question-answering, slack-catchup, slack-catchup-deep-dive-routine, slides-outline-drafting, source-checking, standing-rules-authoring, support-escalation, support-escalation-continuity-routine, tasks-list-hygiene, text-task-briefing, training-opt-out, training-opt-out-coordination-routine, travel-itinerary-management, trial-week-evaluation, trial-week-maintenance-routine, trip-planning-documentation-routine, trip-planning-research, vault-decision, web-form-preparation, website-change-watch, weekend-planning.

Unofficial community pack, MIT licensed. Checked 2026-12-25; pricing and limits live in the [reference](../../agents/doti/pricing-and-limits.md), with NOT VERIFIED marked where unconfirmed.
