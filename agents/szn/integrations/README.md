# szn — integrations

[szn overview](../README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with szn or its maker. Unconfirmed items are marked NOT VERIFIED.

How each documented connection or channel should be scoped, tested and revoked.

## Index (12 items)

- [Scoping szn Google Calendar access to read-only first](google-calendar-read-scope.md) — You want scheduling help without giving write access on day one
- [Forwarded email versus connected Gmail for szn](gmail-forward-versus-connect.md) — You need inbox help but are unsure how much access to grant
- [Building a recipient allowlist before any outreach](contacts-allowlist-sync.md) — Szn should only ever contact people and businesses you named
- [The iMessage thread as szn control plane](imessage-thread-control-plane.md) — One thread is both your control panel and your audit trail
- [Using szn own email address as its identity](szn-own-email-identity.md) — Recipients must know a representative, not you, is writing
- [Handling callbacks to szn own phone number](szn-own-phone-callbacks.md) — Businesses call back the number szn called from
- [Photo intake from your camera roll for szn](camera-roll-photo-intake.md) — A photo of a bill, menu or notice needs action, not just description
- [Voice-note intake with a text read-back](voice-note-intake-pipeline.md) — You delegate while walking and precision still matters
- [Forwarded-email intake without forwarding your life](forwarded-email-intake.md) — One message needs action and the rest of the inbox does not
- [Web browsing with source capture for szn](web-browsing-source-capture.md) — A comparison is only useful if you can check the sources
- [Third-party calendar invites handled by szn](third-party-calendar-invites.md) — Invites arrive from people szn is coordinating with
- [Verifying a Google disconnect from szn](google-disconnect-verification.md) — You connected Google for a trial and want proof it is gone

Grounding: szn is documented as an early-preview, invitation-gated, messaging-first representative (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25, and the iMessage connection method is not publicly documented; treat any capability not visible in your account as unavailable, not as a soft yes.
