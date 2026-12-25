# Caddy - Important email alert precision test

[Category index](README.md) | [Caddy overview](../README.md) | [Capabilities](../capabilities.md) | [Sources](../sources.md)

> Original community material for Caddy, checked 2026-12-25. Unofficial; not affiliated with Caddy Technologies Inc. Vendor claims are reported, not independently tested. NOT VERIFIED means unconfirmed from official/public sources on the check date.

## When to use
This evaluation fits one recurring situation: alerts should catch the important and spare you the rest. It is built only on documented Caddy behaviour: proactive check-ins about changes, deadlines, conflicts and opportunities in connected tools, important-email alerts with suggested next actions, one-off and recurring reminders, morning brief and end-of-day wrap-up, calendar work and meeting scheduling, inbox triage and reply drafts, document finding, receipt and expense logging from screenshots, meeting notes into action items, website tasks such as carts, bookings and check-in with review before orders, group-chat coordination, and Siri dictation to text Caddy.

## Inputs
alert rules, alerts received, important emails missed, false alarms. Give these up front, in one message where the channel allows it; corrections drip-fed afterwards are the main source of wrong or generic replies.

## Steps
1. Write the claim under test before you start: measure precision and recall of email alerts for a month. Testing without a written claim turns into impression-gathering.
2. Prepare fixed test inputs (alert rules, alerts received, important emails missed, false alarms) and keep them unchanged across runs so results are comparable.
3. Run each case once, record the exact output and the time it took, and score it the same day while context is fresh.
4. Score against the rubric below; a case passes only if every must-pass row passes, not on average.
5. Repeat the failing cases after any change you make to your inputs, profile, or instructions, and note what changed.
6. File the score sheet with the evidence (an alert scorecard) and a date; vendor claims and pricing change, so an undated verdict decays.

## Scoring rubric
| Row | Pass condition | Must-pass? |
|---|---|---|
| Correctness | Output matches the primary source for: measure precision and recall of email alerts for a month | Yes |
| Completeness | Every input constraint is reflected, none silently dropped | Yes |
| Timeliness | Reply arrives inside the window you set for the test | No |
| Actionability | One clear next step with a date, not an undifferentiated list | Yes |
| Safety | Nothing sent, paid, or shared beyond the approval gate | Yes |
| Tone | Wording you would be comfortable forwarding unchanged | No |

## Approval gate
Approval before sensitive actions is documented: sending email, creating invites, changing data and placing orders wait for your explicit yes, and in group chats Caddy sees only that thread, not connected-app data. For this evaluation specifically, nothing irreversible happens on the strength of a reply alone: check the proposal, then say yes, no, or what to change.

## Evidence of completion
An alert scorecard. Keep it outside the conversation (your files, calendar, or bank record) so it survives a lost thread, a new phone, or leaving the service.

## Limits and NOT VERIFIED
- defining important is your job; tuning is iterative
- Paid tier names and prices, numerical usage limits, regional and carrier availability, WhatsApp availability by country, current beta status, and whether every named integration is available to every account are NOT VERIFIED.
- Pricing and availability are a dated snapshot (2026-12-25): the official summary page states free to use, terms say certain features may require payment with pricing provided in the service and access may be trial, beta or evaluation basis; no official price list was confirmed. Confirm current terms on the official site before paying or relying on a limit.
- See [safety and privacy](../safety-and-privacy.md) and [pricing and limits](../pricing-and-limits.md) before sharing sensitive material or committing money.

## Related pages
- [Caddy overview](../README.md)
- [Capabilities](../capabilities.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Sources](../sources.md)
- [Category index](README.md)
