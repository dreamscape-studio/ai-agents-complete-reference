# Instinct scripts

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

Safe, standard-library-only Python helpers for planning delegation to Instinct: briefs, approval checklists, ceiling maths, and evidence logs. None of them contact Instinct, use the network, handle credentials, or move money; they prepare and check your side of the errand. Each runs with `--help`.

Items in this category: 20.

- [Delegation brief builder](delegation_brief_builder.py) — Build a complete Instinct delegation brief from goal, constraints, gate, evidence, and fallback. Run: `python3 delegation_brief_builder.py --help`.
- [Approval gate checklist generator](approval_gate_checklist.py) — Print the right pre-approval checklist for a booking, payment, send, or bill. Run: `python3 approval_gate_checklist.py --help`.
- [Errand cost estimator](errand_cost_estimator.py) — Estimate time saved by delegating an errand, net of briefing and checking. Run: `python3 errand_cost_estimator.py --help`.
- [Booking window planner](booking_window_planner.py) — Validate a seating window and draft the booking request message. Run: `python3 booking_window_planner.py --help`.
- [Bill due tracker](bill_due_tracker.py) — Sort upcoming bills by due date and total what needs approval. Run: `python3 bill_due_tracker.py --help`.
- [Timezone converter for travel times](timezone_converter.py) — Convert a time between UTC offsets so arrival promises stay honest. Run: `python3 timezone_converter.py --help`.
- [Tip and split calculator](tip_split_calculator.py) — Split a restaurant bill with tip across the party. Run: `python3 tip_split_calculator.py --help`.
- [Flight delay option scorer](flight_delay_option_scorer.py) — Rank rebooking options by arrival, cost, and baggage handling. Run: `python3 flight_delay_option_scorer.py --help`.
- [Reschedule message builder](reschedule_message_builder.py) — Draft a secure-first reschedule request for an appointment or reservation. Run: `python3 reschedule_message_builder.py --help`.
- [Connected accounts register printer](connected_accounts_register.py) — Print a markdown register of connected accounts with revocation steps. Run: `python3 connected_accounts_register.py --help`.
- [Monthly ceiling tracker](monthly_ceiling_tracker.py) — Track delegated spending against your monthly ceiling. Run: `python3 monthly_ceiling_tracker.py --help`.
- [Confirmation evidence log](confirmation_evidence_log.py) — Format a booking or payment confirmation for your own records. Run: `python3 confirmation_evidence_log.py --help`.
- [Channel fallback planner](channel_fallback_planner.py) — Plan primary and fallback channels for reaching Instinct. Run: `python3 channel_fallback_planner.py --help`.
- [Quiet hours checker](quiet_hours_checker.py) — Check whether a time falls inside your quiet hours, overnight included. Run: `python3 quiet_hours_checker.py --help`.
- [Shopping list prioritizer](shopping_list_prioritizer.py) — Fit a shopping list to a budget by priority. Run: `python3 shopping_list_prioritizer.py --help`.
- [Inbox triage scorer](inbox_triage_scorer.py) — Rank inbox decision items by deadline and importance. Run: `python3 inbox_triage_scorer.py --help`.
- [Calendar conflict finder](calendar_conflict_finder.py) — Find overlapping events before a reschedule creates a double-booking. Run: `python3 calendar_conflict_finder.py --help`.
- [Refund deadline calculator](refund_deadline_calculator.py) — Work out when a promised refund becomes a chase or a dispute. Run: `python3 refund_deadline_calculator.py --help`.
- [Delegation risk scorer](delegation_risk_scorer.py) — Score an errand's risk and get the right approval gate. Run: `python3 delegation_risk_scorer.py --help`.
- [Weekly review generator](weekly_review_generator.py) — Generate the weekly accountability review skeleton with ceiling maths. Run: `python3 weekly_review_generator.py --help`.

[Instinct overview](../README.md)
