# Caddy - Wedding party planning group chat standing rule

[Category index](README.md) | [Caddy overview](../README.md) | [Capabilities](../capabilities.md) | [Sources](../sources.md)

> Original community material for Caddy, checked 2026-12-25. Unofficial; not affiliated with Caddy Technologies Inc. Vendor claims are reported, not independently tested. NOT VERIFIED means unconfirmed from official/public sources on the check date.

## When to use
Use this automation rule when a wedding party plans across cities with money and deadlines involved. It is built only on documented Caddy behaviour: proactive check-ins about changes, deadlines, conflicts and opportunities in connected tools, important-email alerts with suggested next actions, one-off and recurring reminders, morning brief and end-of-day wrap-up, calendar work and meeting scheduling, inbox triage and reply drafts, document finding, receipt and expense logging from screenshots, meeting notes into action items, website tasks such as carts, bookings and check-in with review before orders, group-chat coordination, and Siri dictation to text Caddy.

## Inputs
wedding date, party members, budget contributions, booking deadlines. Give these up front, in one message where the channel allows it; corrections drip-fed afterwards are the main source of wrong or generic replies.

## Steps
1. State the standing rule as trigger plus action: when the trigger occurs, coordinate bookings and contributions with owner tracking.
2. Bound it before you enable it: inputs (wedding date, party members, budget contributions, booking deadlines), quiet hours, maximum frequency, and an expiry or review date.
3. Run it once manually, or on the next natural trigger, and check the output against what you would have wanted.
4. Tune in plain words after the first two firings: earlier, later, rarer, or only for named cases.
5. Add a stop condition you control (a word, a setting, or simply telling it to stop) and test that the stop is acknowledged.
6. Review the firings monthly against the evidence (bookings confirmed and costs split recorded); a rule nobody reviews becomes noise or, worse, a stale instruction.

## Rule specification
- **Trigger:** the dated event or cadence named in your request.
- **Action:** coordinate bookings and contributions with owner tracking.
- **Frequency cap:** state a maximum; uncapped rules become spam.
- **Quiet hours:** state them in your timezone.
- **Expiry / review:** a date on which the rule is re-approved or stops.
- **Stop word:** how you halt it, tested once.

## Approval gate
Approval before sensitive actions is documented: sending email, creating invites, changing data and placing orders wait for your explicit yes, and in group chats Caddy sees only that thread, not connected-app data. For this automation rule specifically, nothing irreversible happens on the strength of a reply alone: check the proposal, then say yes, no, or what to change.

## Evidence of completion
Bookings confirmed and costs split recorded. Keep it outside the conversation (your files, calendar, or bank record) so it survives a lost thread, a new phone, or leaving the service.

## Limits and NOT VERIFIED
- financial details in group threads are visible to everyone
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
