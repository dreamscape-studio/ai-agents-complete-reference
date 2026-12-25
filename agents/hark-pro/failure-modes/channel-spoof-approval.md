# Channel spoof approval — Hark Pro failure-mode

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when a message on a chat channel impersonating your approval. It is grounded in Hark Pro's documented surfaces: Handoff cloud browser, Projects, Panels, Action Buttons, persistent memory, the encrypted vault, Slack and iMessage/RCS surfaces, and approval checks. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for a message on a chat channel impersonating your approval in one sentence, with deadline and timezone
- Source records or links Hark Pro should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the spoof incident record with channel rules will be filed outside Hark Pro

## Steps

1. Describe how a message on a chat channel impersonating your approval fails in observable terms: what you would see, and how quickly you would notice.
2. Name the earliest warning signal and who or what watches for it; unmonitored failure modes are just surprises.
3. Write the containment move first (stop, revoke, freeze, switch route) before any repair attempt.
4. Repair from source records, not from the agent's account of what happened, and preserve timestamps and amounts.
5. Close with the spoof incident record with channel rules: root cause, harm undone, and the standing rule changed so the same failure cannot repeat silently.

## Approval gate

Stop and get an explicit yes before approving money actions by text. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the spoof incident record with channel rules exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Usage quotas are published only as tier multiples, so no exact task allowance is assumed; country availability and Hark Card general availability are NOT VERIFIED.
- Whether Hark Pro supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is approving money actions by text; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Hark Pro failure-modes](README.md)
- [Hark Pro overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
