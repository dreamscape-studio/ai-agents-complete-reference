# Spanish restaurant booking — Instinct localization

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when booking tables in Spanish with dietary needs stated clearly. It is grounded in Instinct's documented surfaces: conversational errands by text and phone, restaurant and travel handling, rescheduling, bill sorting and payment after approval, and connected email, calendar, documents and shopping apps. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- Language, region, date/number formats and currency for booking tables in Spanish with dietary needs stated clearly
- Terms that must stay untranslated and the required tone register
- Source text with meaning-critical items highlighted
- A fluent human reviewer for external or binding text
- Where approved phrasing in the booking confirmation in both languages will be reused from

## Steps

1. Fix the language, region, date and number formats, and currency for booking tables in Spanish with dietary needs stated clearly before any content is produced.
2. Give Instinct the terms that must stay untranslated (names, product terms, legal phrases) and the tone register required.
3. Draft first, then check meaning-critical items (amounts, dates, negations, deadlines) against the source text.
4. Have a fluent human review anything sent externally or legally binding; machine fluency is not verification.
5. File the booking confirmation in both languages with the approved phrasing so later tasks reuse it instead of re-translating from scratch.

## Approval gate

Stop and get an explicit yes before misstating allergies in translation. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the booking confirmation in both languages exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.
- Whether Instinct supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is misstating allergies in translation; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Instinct localization](README.md)
- [Instinct overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
