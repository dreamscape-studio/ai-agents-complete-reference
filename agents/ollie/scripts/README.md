# Ollie scripts

[Ollie overview](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Safe standard-library Python tools for migration work. Run with `--help`; local files only, no network, no credentials.

## Index (20)

- [Family workflow inventory](family_workflow_inventory.py) - Rank family workflows by frequency x criticality from CSV
- [Migration planner](migration_planner.py) - Dated phased migration plan from a start date
- [Briefing reconstructor](briefing_reconstructor.py) - Render a shared family briefing from JSON
- [Export completeness check](export_completeness_check.py) - Check an export for expected workflow categories
- [Reminder rule extractor](reminder_rule_extractor.py) - Pull reminder-like lines from saved thread text
- [Calendar conflict scanner](calendar_conflict_scanner.py) - Find overlapping CSV events, same-person first
- [Ics event builder](ics_event_builder.py) - Build an .ics calendar file from CSV events
- [Grocery list merger](grocery_list_merger.py) - Merge and deduplicate grocery lists with quantities
- [Meal plan rotator](meal_plan_rotator.py) - Rotate meals across days without immediate repeats
- [Subscription refund estimator](subscription_refund_estimator.py) - Estimate prorated refund to match against statements
- [Message metering estimator](message_metering_estimator.py) - Model the historical metered tiers at a given volume
- [Access revocation register](access_revocation_register.py) - Report email/calendar grants still open or unverified
- [Replacement scorer](replacement_scorer.py) - Weighted scoring of replacement candidates incl. no-agent
- [Workflow criticality ranker](workflow_criticality_ranker.py) - Rank workflows by harm of a missed instance
- [Export redactor](export_redactor.py) - Redact emails, phones, URLs and named words from exports
- [Archive manifest builder](archive_manifest_builder.py) - SHA-256 manifest of a migration archive folder
- [Deadline alert planner](deadline_alert_planner.py) - Two-stage prepare/last-safe alerts per deadline
- [Briefing cadence simulator](briefing_cadence_simulator.py) - Interruptions and reply volume by briefing cadence
- [Household memory indexer](household_memory_indexer.py) - Index household notes by heading and tag
- [Migration progress tracker](migration_progress_tracker.py) - Per-phase migration completion, blocked items first
