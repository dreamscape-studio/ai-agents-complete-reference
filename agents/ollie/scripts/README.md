# Ollie scripts

[Ollie overview](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Safe standard-library Python tools for migration work. Run with `--help`; local files only, no network, no credentials.

## Index (20)

- [family_workflow_inventory.py](family_workflow_inventory.py) - Rank family workflows by frequency x criticality from CSV
- [migration_planner.py](migration_planner.py) - Dated phased migration plan from a start date
- [briefing_reconstructor.py](briefing_reconstructor.py) - Render a shared family briefing from JSON
- [export_completeness_check.py](export_completeness_check.py) - Check an export for expected workflow categories
- [reminder_rule_extractor.py](reminder_rule_extractor.py) - Pull reminder-like lines from saved thread text
- [calendar_conflict_scanner.py](calendar_conflict_scanner.py) - Find overlapping CSV events, same-person first
- [ics_event_builder.py](ics_event_builder.py) - Build an .ics calendar file from CSV events
- [grocery_list_merger.py](grocery_list_merger.py) - Merge and deduplicate grocery lists with quantities
- [meal_plan_rotator.py](meal_plan_rotator.py) - Rotate meals across days without immediate repeats
- [subscription_refund_estimator.py](subscription_refund_estimator.py) - Estimate prorated refund to match against statements
- [message_metering_estimator.py](message_metering_estimator.py) - Model the historical metered tiers at a given volume
- [access_revocation_register.py](access_revocation_register.py) - Report email/calendar grants still open or unverified
- [replacement_scorer.py](replacement_scorer.py) - Weighted scoring of replacement candidates incl. no-agent
- [workflow_criticality_ranker.py](workflow_criticality_ranker.py) - Rank workflows by harm of a missed instance
- [export_redactor.py](export_redactor.py) - Redact emails, phones, URLs and named words from exports
- [archive_manifest_builder.py](archive_manifest_builder.py) - SHA-256 manifest of a migration archive folder
- [deadline_alert_planner.py](deadline_alert_planner.py) - Two-stage prepare/last-safe alerts per deadline
- [briefing_cadence_simulator.py](briefing_cadence_simulator.py) - Interruptions and reply volume by briefing cadence
- [household_memory_indexer.py](household_memory_indexer.py) - Index household notes by heading and tag
- [migration_progress_tracker.py](migration_progress_tracker.py) - Per-phase migration completion, blocked items first
