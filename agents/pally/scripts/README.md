# Pally — Scripts

[Pally overview](../README.md)

Safe standard-library Python helpers for costs, logs and checks. Each script is standard-library only, makes no network calls, and supports `--help`.

**Items: 20**

- [Booking Total](booking_total.py) — Total cost of a booking including nightly rate, fees and tax, so an approval quotes the charged total.
- [Direct Vs Agent](direct_vs_agent.py) — Compare an agent-arranged total with booking direct on identical terms; a positive difference means direct is cheaper.
- [Cloud Mac Breakeven](cloud_mac_breakeven.py) — Hours of your time the $95/month Cloud Mac must save each month to break even at your hourly value.
- [Refund Timeline](refund_timeline.py) — Days since a refund was promised, and days left before an escalation deadline you set.
- [Call Log Summary](call_log_summary.py) — Summarise a CSV call log with columns date,business,outcome,reference; counts outcomes and lists missing references.
- [Connection Register Check](connection_register_check.py) — Check a CSV connection register (account,connected,scope,revoke) for rows missing a revocation path or scope.
- [Approval Gate Score](approval_gate_score.py) — Score an approval request: pass flags for total, terms, direct comparison and fee answer.
- [Reminder Lead Time](reminder_lead_time.py) — Latest moment to send a reminder given an event time and preparation minutes needed.
- [Timezone Convert](timezone_convert.py) — Convert a time between timezones for calendar briefs while travelling (standard library zoneinfo).
- [Quiet Hours Check](quiet_hours_check.py) — Check whether a HH:MM time falls inside quiet hours that may wrap past midnight.
- [Weekly Spend Total](weekly_spend_total.py) — Total a CSV spend log (date,item,amount) and compare it with a monthly ceiling.
- [Cost Split](cost_split.py) — Split a group cost evenly, with remainder cents assigned to the first people so shares sum exactly.
- [Subscription Renewal](subscription_renewal.py) — Days until a subscription renewal and the last safe cancellation date given a notice period.
- [Price Watch Threshold](price_watch_threshold.py) — Whether a watched price has crossed your target, and by how much.
- [Evidence Score](evidence_score.py) — Score evidence of done: confirmation, receipt, source link and calendar match.
- [Exit Readiness](exit_readiness.py) — Exit readiness from counts of connections, connections with revocation steps, and exported confirmations.
- [Usage Log Summary](usage_log_summary.py) — Summarise a CSV usage log (date,tasks) to measure your workload against Pally's unpublished limit.
- [Chase Schedule](chase_schedule.py) — Generate chase dates: first chase, one reminder, then stop and escalate.
- [Channel Fallback](channel_fallback.py) — Print a fallback order for channels, putting your tested channels first.
- [Monthly Ceiling Check](monthly_ceiling_check.py) — Check plan, Cloud Mac and purchases against one monthly ceiling.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
