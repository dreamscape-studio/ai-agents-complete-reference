# Town troubleshooting: Double Reply Shared Inbox

[Town overview](../README.md) | [All troubleshooting](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial original reference (MIT), checked 2026-12-25. Documented Town claims, not independently tested; unconfirmed items marked NOT VERIFIED. See [sources](../sources.md).

## Focus
Two Townies replied to the same shared-inbox thread.

## Symptom
Two Townies replied to the same shared-inbox thread.

## First checks
1. Stop the affected routine/task if it can send, schedule or spend wrongly.
2. Check plan gates and remaining credits; several failures are caps, not bugs.
3. Check the connected account: scope, expired authorisation, or the third-party service itself.
4. Compare the Townie's claim with source mail/calendar/doc evidence.

## Likely causes in Town context
- Standing rule too vague (priority tiers, quiet hours, approval gate not written down).
- Learned contacts/priorities/style drifted from your current role.
- Routine scope too broad for its credit ceiling or trigger too sensitive.
- Integration scope changed or a second Townie acted on the same thread.

## Fix and retest
Change one rule, repeat it back, retest on low-stakes mail/meetings, and watch the next two runs. Preserve timestamps, drafts and confirmations; if money or external messages were affected, contact the counterparty directly and write an incident note.

## Escalate when
The Townie cannot explain what it accessed, acted without approval, or repeats the failure after a rule change: revoke the relevant access first, then diagnose.
