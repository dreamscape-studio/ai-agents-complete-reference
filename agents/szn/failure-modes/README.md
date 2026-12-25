# szn — failure modes

[szn overview](../README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with szn or its maker. Unconfirmed items are marked NOT VERIFIED.

Named ways delegation goes wrong, how to detect each one, and how to contain it.

## Index (10 items)

- [Failure mode: the wrong business was called](wrong-business-called.md) — Two businesses share a name and the wrong one gets your details
- [Failure mode: a confirmation that does not exist](hallucinated-confirmation.md) — A fluent summary invents a booking reference
- [Failure mode: double booking through duplicate asks](double-booking-szn.md) — The same need delegated twice books twice
- [Failure mode: acting on a stale price](stale-price-acted-on.md) — A browsed price changes before purchase or booking
- [Failure mode: recipient thinks szn is you](recipient-identity-confusion.md) — Disclosure was skipped or too subtle and trust is damaged
- [Failure mode: booking shifted by a time zone](timezone-shift-booking.md) — A correct time in the wrong zone misses the appointment
- [Failure mode: an opt-out was ignored](opt-out-ignored.md) — A STOP or refusal did not stop later contact
- [Failure mode: instructions hidden in forwarded mail](injection-via-forwarded-mail.md) — Third-party text tries to redirect szn to send, pay or disclose
- [Failure mode: the thread goes silent mid-task](silent-thread-outage.md) — No reply while a deadline approaches
- [Failure mode: acting on a transcript error](transcript-error-acted-on.md) — A misheard number or date becomes a booking

Grounding: szn is documented as an early-preview, invitation-gated, messaging-first representative (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25, and the iMessage connection method is not publicly documented; treat any capability not visible in your account as unavailable, not as a soft yes.
