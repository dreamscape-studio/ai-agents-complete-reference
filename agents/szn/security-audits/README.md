# szn — security audits

[szn overview](../README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with szn or its maker. Unconfirmed items are marked NOT VERIFIED.

Periodic checks of consent, scopes, retention, identity and spending authority.

## Index (10 items)

- [Per-channel consent audit for szn](per-channel-consent-audit.md) — Consent settings drift as tasks accumulate
- [Connected Google scope audit for szn](google-scope-audit-szn.md) — Granted scopes are broader than remembered
- [Recipient allowlist audit for szn](recipient-allowlist-audit.md) — The allowlist grows by accretion and nobody prunes it
- [Transcript and recording retention audit](transcript-retention-audit.md) — Recordings and transcripts accumulate until deletion
- [Spending authority audit for szn](spending-authority-audit.md) — Ceilings set in month one may not match month three
- [Prompt-injection surface audit for szn](injection-surface-audit-szn.md) — Every input channel is also an instruction channel
- [Identity disclosure audit for szn outreach](identity-disclosure-audit.md) — Recipients must always know a representative contacted them
- [Opt-out compliance audit for szn](opt-out-compliance-audit.md) — A single ignored STOP can end trust and break rules
- [Secrets-in-thread audit for szn](secrets-in-thread-audit.md) — Codes and card numbers creep into long threads
- [Exit and deletion readiness audit for szn](exit-deletion-audit-szn.md) — Leaving should take an afternoon, not a project

Grounding: szn is documented as an early-preview, invitation-gated, messaging-first representative (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25, and the iMessage connection method is not publicly documented; treat any capability not visible in your account as unavailable, not as a soft yes.
