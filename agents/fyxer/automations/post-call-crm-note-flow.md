# Post-call CRM note Flow — Fyxer

[Fyxer reference](../README.md) | [automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

After external sales calls, draft the CRM note and follow-up list from the meeting summary for the rep to paste and correct.

## Inputs

- CRM note fields
- call types in scope

## Steps

1. Write the automation as a contract: if this trigger, then this drafted CRM notes, never these actions.
2. Test the edge cases first: empty input, duplicate trigger, holiday, and time-zone change.
3. Keep approvals on for any external or irreversible step, however routine it feels.
4. Log each run with inputs, output link, and corrections so drift is visible.
5. Set an expiry or review date; automations outlive the need that created them.

## Automation contract

| Field | Entry |
|---|---|
| Trigger or schedule |  |
| Inputs and scope |  |
| Artefact each run |  |
| Never do |  |
| Failure alert goes to |  |
| Pause method and owner |  |
| Review or expiry date |  |

## Approval gate

Nothing leaves the team until a named reviewer approves the exact text and audience. Chat answers and Flow output are retrieval, not truth; open the source thread first.

## Evidence of completion

- The drafted CRM notes exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the drafted CRM notes were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final drafted CRM notes are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Chat answers can omit or misattribute context across Spaces; citations must be opened, not trusted from the summary.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
