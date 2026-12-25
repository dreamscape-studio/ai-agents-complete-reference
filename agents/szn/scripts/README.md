# szn — scripts library

[szn overview](../README.md)

Safe local Python 3 standard-library utilities for evaluating and operating szn: consent, task, spending, evidence and claim registers; prompt linting; secret scanning; timezone and quiet-hours checks; markdown link, title and length audits. No network access. Each script supports `--help` and exits non-zero when it finds a problem.

> Grounding: szn is documented as an early-preview / invitation-gated, messaging-first assistant (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25; treat every unconfirmed capability below as conditional on it being available in your account.

## Index (20 scripts)

- [Consent register check](consent_register_check.py) — Validate a per-channel consent CSV for szn outreach. Run `python3 consent_register_check.py --help`.
- [Task log summary](task_log_summary.py) — Summarise a delegated-task CSV by verdict and cost. Run `python3 task_log_summary.py --help`.
- [Approval gate lint](approval_gate_lint.py) — Check a delegation prompt contains gate, ceiling, evidence, timezone and fallback. Run `python3 approval_gate_lint.py --help`.
- [Secret scanner](secret_scanner.py) — Scan a draft thread export for secret-like patterns without printing values. Run `python3 secret_scanner.py --help`.
- [Retention due list](retention_due.py) — List tasks whose self-imposed deletion date has arrived. Run `python3 retention_due.py --help`.
- [Cost ceiling check](cost_ceiling.py) — Total a spending CSV against a monthly ceiling. Run `python3 cost_ceiling.py --help`.
- [Prompt placeholder check](prompt_placeholder_check.py) — Find unfilled [placeholders] in a prompt before sending. Run `python3 prompt_placeholder_check.py --help`.
- [Contact allowlist check](contact_allowlist_check.py) — Check planned recipients against an allowlist and a blocklist. Run `python3 contact_allowlist_check.py --help`.
- [Timezone window converter](timezone_window.py) — Convert a proposed time window between timezones. Run `python3 timezone_window.py --help`.
- [Evidence register check](evidence_register_check.py) — Find bookings or purchases missing confirmation evidence. Run `python3 evidence_register_check.py --help`.
- [Claim register check](claim_register_check.py) — Flag unverified claims not marked NOT VERIFIED. Run `python3 claim_register_check.py --help`.
- [Markdown link check](markdown_link_check.py) — Check relative links in a markdown tree resolve to files. Run `python3 markdown_link_check.py --help`.
- [Duplicate title check](duplicate_title_check.py) — Find duplicate first headings across markdown files. Run `python3 duplicate_title_check.py --help`.
- [Markdown audit](markdown_audit.py) — Report word counts and flag thin markdown files. Run `python3 markdown_audit.py --help`.
- [Incident timeline](incident_timeline.py) — Sort incident events and show gaps between them. Run `python3 incident_timeline.py --help`.
- [Follow-up due list](followup_due.py) — List open follow-ups past their due date. Run `python3 followup_due.py --help`.
- [Quiet hours check](quiet_hours_check.py) — Test whether a time falls inside quiet hours, including overnight windows. Run `python3 quiet_hours_check.py --help`.
- [Budget split calculator](budget_split.py) — Split a monthly ceiling across plan, credits and purchases. Run `python3 budget_split.py --help`.
- [Deletion checklist generator](deletion_checklist_gen.py) — Generate a markdown exit/deletion checklist from a connections register. Run `python3 deletion_checklist_gen.py --help`.
- [Weekly review generator](weekly_review_gen.py) — Generate a weekly review markdown sheet from a task log CSV. Run `python3 weekly_review_gen.py --help`.
