# Memory sensitivity audit — Hark Pro security-audit

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when auditing persistent memory for sensitive facts that should not steer tasks. It is grounded in Hark Pro's documented surfaces: Handoff cloud browser, Projects, Panels, Action Buttons, persistent memory, the encrypted vault, Slack and iMessage/RCS surfaces, and approval checks. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for auditing persistent memory for sensitive facts that should not steer tasks in one sentence, with deadline and timezone
- Source records or links Hark Pro should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the memory audit with deletions confirmed will be filed outside Hark Pro

## Steps

1. Scope the audit to auditing persistent memory for sensitive facts that should not steer tasks only: list the accounts, scopes, people and data classes actually in reach.
2. Collect evidence from the source systems (settings pages, registers, logs), not from Hark Pro's summary of itself.
3. Test the risky path deliberately in a safe way, for example whether keeping medical or financial details in memory unnecessarily can happen without an approval prompt.
4. Record each finding as pass, fail or NOT VERIFIED with the evidence link or screenshot name beside it.
5. Fix or revoke first, re-test second, and file the memory audit with deletions confirmed with a review date; an audit without a re-test is only a list.

## Approval gate

Stop and get an explicit yes before keeping medical or financial details in memory unnecessarily. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the memory audit with deletions confirmed exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Usage quotas are published only as tier multiples, so no exact task allowance is assumed; country availability and Hark Card general availability are NOT VERIFIED.
- Whether Hark Pro supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is keeping medical or financial details in memory unnecessarily; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Hark Pro security-audits](README.md)
- [Hark Pro overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
