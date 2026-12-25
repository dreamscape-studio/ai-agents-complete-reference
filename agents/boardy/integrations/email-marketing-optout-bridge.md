# Boardy - Marketing email and SMS opt-out bridge

[Category index](README.md) | [Boardy overview](../README.md) | [Capabilities](../capabilities.md) | [Sources](../sources.md)

> Original community material for Boardy, checked 2026-12-25. Unofficial; not affiliated with Boardy. Vendor claims are reported, not independently tested. NOT VERIFIED means unconfirmed from official/public sources on the check date.

## When to use
Reach for this integration guide in the situation it was written for: signup enrols you in marketing content you may not want. It is built only on documented Boardy behaviour: conversational intake, matching beyond your own network, double opt-in introductions, scheduling help after an intro including CC scheduling and Google Calendar connection, optional meeting participation in Google Meet, Zoom or Microsoft Teams, and AI-assistant-drafted briefs you approve before sending.

## Inputs
inbox rules, STOP handling, unsubscribe links, podcast or newsletter enrolment. Give these up front, in one message where the channel allows it; corrections drip-fed afterwards are the main source of wrong or generic replies.

## Steps
1. Decide what this connection is for in one line: set opt-outs deliberately instead of filtering silently. If you cannot state it, do not connect anything yet.
2. List exactly what would be read and what would be written (inbox rules, STOP handling, unsubscribe links, podcast or newsletter enrolment); treat any scope you cannot explain as a reason to pause.
3. Connect the narrowest option available, on one account, and run one low-stakes test whose correct answer you already know.
4. Compare the result against the source system directly, not against the assistant's summary of it.
5. Write down the disconnect path while you still remember it, and put a review date in your own calendar.
6. Keep the evidence of the test (opt-out confirmations saved); if behaviour drifts later, that baseline is how you prove what changed.

## Boundary table
| Direction | What moves | Rule |
|---|---|---|
| Reads | inbox rules, STOP handling, unsubscribe links, podcast or newsletter enrolment | Narrowest scope that does the job |
| Writes | Only what you approve case by case | No silent writes to records of truth |
| Never | Passwords, one-time codes, full card or ID numbers | Not in chat, not in notes, not in screenshots |

## Approval gate
Every introduction is double opt-in: Boardy asks both people first, contact details are shared only after both agree, and a decline is a complete answer that must not be argued with or routed around. For this integration guide specifically, nothing irreversible happens on the strength of a reply alone: check the proposal, then say yes, no, or what to change.

## Evidence of completion
Opt-out confirmations saved. Keep it outside the conversation (your files, calendar, or bank record) so it survives a lost thread, a new phone, or leaving the service.

## Limits and NOT VERIFIED
- marketing opt-in mechanics are documented in privacy materials; read them
- Exact daily introduction cap numbers, the customer-introduction cap number, partner or event pricing, any paid Pro tier price, and any public product API are NOT VERIFIED on official pages checked.
- Pricing and availability are a dated snapshot (2026-12-25): talking to Boardy and introductions are free per the official FAQ; paid extras exist (for example a partner model for events) with prices NOT VERIFIED, and the only official $100/month figure found is the narrow Kill the Cal CC-scheduling condition in the terms. Confirm current terms on the official site before paying or relying on a limit.
- See [safety and privacy](../safety-and-privacy.md) and [pricing and limits](../pricing-and-limits.md) before sharing sensitive material or committing money.

## Related pages
- [Boardy overview](../README.md)
- [Capabilities](../capabilities.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Sources](../sources.md)
- [Category index](README.md)
