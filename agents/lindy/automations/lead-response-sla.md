# Lead response SLA automation — Lindy automation

> Unofficial community reference, checked 2026-12-25. Not affiliated with Lindy or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when alerting when new leads wait beyond the response target. It is grounded in Lindy's documented surfaces: Slack/Teams teammate work, connected inbox, calendar, CRM and documents, meeting notes, phone calls, routines, approval guardrails, per-active-user seats and the shared expiring credit pool. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for alerting when new leads wait beyond the response target in one sentence, with deadline and timezone
- Source records or links Lindy should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the SLA alert log with response times will be filed outside Lindy

## Steps

1. Define the trigger, the silence condition, and the maximum run frequency for alerting when new leads wait beyond the response target before switching anything on.
2. Run it report-only for the first cycle so false positives surface while they are still harmless.
3. Add one write action at a time, each with the approval gate below, and keep an off switch a human can reach without Lindy.
4. Cap cost and volume per run, and make the automation stop and report rather than retry when the source data looks wrong.
5. Review the first month of outputs, delete rules that never fired usefully, and keep the SLA alert log with response times as the run record.

## Approval gate

Stop and get an explicit yes before sending lead replies unapproved. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the SLA alert log with response times exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Lindy's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Official pricing pages conflicted on the check date, so entry price and credits must be verified in workspace Billing or checkout; HIPAA use requires Enterprise with a signed BAA.
- Whether Lindy supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is sending lead replies unapproved; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Lindy automations](README.md)
- [Lindy overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
