# Timezone automation rules — Manus localization

> Unofficial community reference, checked 2026-12-25. Not affiliated with Manus or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when scheduling automations across timezones explicitly. It is grounded in Manus's documented surfaces: Wide Research, long multi-step cloud-sandbox tasks, web/mobile/game builds, slides and media, data analysis, cloud browser and Browser Operator, automations, Mail Manus, connectors, Manus Studio and the API. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- Language, region, date/number formats and currency for scheduling automations across timezones explicitly
- Terms that must stay untranslated and the required tone register
- Source text with meaning-critical items highlighted
- A fluent human reviewer for external or binding text
- Where approved phrasing in the schedule record with local times will be reused from

## Steps

1. Fix the language, region, date and number formats, and currency for scheduling automations across timezones explicitly before any content is produced.
2. Give Manus the terms that must stay untranslated (names, product terms, legal phrases) and the tone register required.
3. Draft first, then check meaning-critical items (amounts, dates, negations, deadlines) against the source text.
4. Have a fluent human review anything sent externally or legally binding; machine fluency is not verification.
5. File the schedule record with local times with the approved phrasing so later tasks reuse it instead of re-translating from scratch.

## Approval gate

Stop and get an explicit yes before running jobs at wrong local times. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the schedule record with local times exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Manus's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- There is no fixed published per-task credit price, the upper credit-tier ladder is NOT VERIFIED, and continuity after the 2026 ownership disruption must not be assumed.
- Whether Manus supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is running jobs at wrong local times; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Manus localization](README.md)
- [Manus overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
