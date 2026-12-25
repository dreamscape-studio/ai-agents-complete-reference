# Boski - Price adjustment after purchase standing rule

[Category index](README.md) | [Boski overview](../README.md) | [Capabilities](../capabilities.md) | [Sources](../sources.md)

> Original community material for Boski, checked 2026-12-25. Unofficial; not affiliated with Boski, Inc. Vendor claims are reported, not independently tested. NOT VERIFIED means unconfirmed from official/public sources on the check date.

## When to use
This automation rule fits one recurring situation: an item dropped in price a week after you bought it. It is built only on documented Boski behaviour: finding forgotten subscriptions from email or statements and cancelling selected ones, negotiating lower bills from an invoice, refund claims from a photo or receipt, returns, repairs and paperwork, price comparison including delivery, wishlists and price-drop alerts, checkout after approval, order tracking, appointment or table booking around your calendar per app-store listing, remembered context, and approval before decisions or spending.

## Inputs
receipt, new price evidence, retailer adjustment policy, days since purchase. Give these up front, in one message where the channel allows it; corrections drip-fed afterwards are the main source of wrong or generic replies.

## Steps
1. State the standing rule as trigger plus action: when the trigger occurs, claim the price difference where policy allows.
2. Bound it before you enable it: inputs (receipt, new price evidence, retailer adjustment policy, days since purchase), quiet hours, maximum frequency, and an expiry or review date.
3. Run it once manually, or on the next natural trigger, and check the output against what you would have wanted.
4. Tune in plain words after the first two firings: earlier, later, rarer, or only for named cases.
5. Add a stop condition you control (a word, a setting, or simply telling it to stop) and test that the stop is acknowledged.
6. Review the firings monthly against the evidence (the refund or credit confirmation); a rule nobody reviews becomes noise or, worse, a stale instruction.

## Rule specification
- **Trigger:** the dated event or cadence named in your request.
- **Action:** claim the price difference where policy allows.
- **Frequency cap:** state a maximum; uncapped rules become spam.
- **Quiet hours:** state them in your timezone.
- **Expiry / review:** a date on which the rule is re-approved or stops.
- **Stop word:** how you halt it, tested once.

## Approval gate
Boski is documented as asking for approval before paying or cancelling: every payment, cancellation, booking and message in your name waits for your explicit yes with totals shown first. For this automation rule specifically, nothing irreversible happens on the strength of a reply alone: check the proposal, then say yes, no, or what to change.

## Evidence of completion
The refund or credit confirmation. Keep it outside the conversation (your files, calendar, or bank record) so it survives a lost thread, a new phone, or leaving the service.

## Limits and NOT VERIFIED
- adjustment policies are retailer goodwill, not a right everywhere
- Exact weekly usage allowance, credit pack prices, which retailers or sites block its browser, regional availability of every feature, and independent reliability evidence are NOT VERIFIED; Boski Protection is capped at $200, paid-plan only, region- and time-limited.
- Pricing and availability are a dated snapshot (2026-12-25): free weekly usage allowance that refills each week with the exact allowance unpublished, Regular at $5/week for double the weekly allowance, optional credit packs for Regular users with pack prices NOT VERIFIED, cancel anytime per official context. Confirm current terms on the official site before paying or relying on a limit.
- See [safety and privacy](../safety-and-privacy.md) and [pricing and limits](../pricing-and-limits.md) before sharing sensitive material or committing money.

## Related pages
- [Boski overview](../README.md)
- [Capabilities](../capabilities.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Sources](../sources.md)
- [Category index](README.md)
