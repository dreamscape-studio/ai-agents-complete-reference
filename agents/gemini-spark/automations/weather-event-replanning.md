# Weather event replanning — Gemini Spark

[Gemini Spark reference](../README.md) | [automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

When severe weather threatens a planned event, draft indoor alternatives and guest message options.

## Inputs

- event details
- guest list

## Steps

1. Write the automation as a contract: if this trigger, then this weather contingency draft, never these actions.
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

Approve the exact message, recipient, and attachments at the confirmation prompt before anything is sent. Never enter sign-in, payment, or sensitive details directly in the task thread; take over the browser for those fields.

## Evidence of completion

- The weather contingency draft exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the weather contingency draft were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final weather contingency draft are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- The feature is experimental; Google warns mistakes and unintended actions are possible, and prompt injection from email, sites, or documents is a documented risk.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
