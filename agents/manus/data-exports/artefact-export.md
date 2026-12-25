# Artefact export — Manus data-export

> Unofficial community reference, checked 2026-12-25. Not affiliated with Manus or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when exporting reports, decks and builds to your storage. It is grounded in Manus's documented surfaces: Wide Research, long multi-step cloud-sandbox tasks, web/mobile/game builds, slides and media, data analysis, cloud browser and Browser Operator, automations, Mail Manus, connectors, Manus Studio and the API. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- An inventory of what must come out for exporting reports, decks and builds to your storage and in what format
- Source counts and date ranges to check the export against
- A destination folder outside Manus that you control
- A list of known export gaps to copy by hand
- The schedule on which the artefact manifest with counts will be refreshed

## Steps

1. List exactly what must come out for exporting reports, decks and builds to your storage, in what format, and where the copy will live outside Manus.
2. Request or perform the export, then open the result and check counts, date ranges and attachments against the source.
3. Note what the export omits (history, rules, connections, media) and copy those gaps by hand into the same folder.
4. Store the copy with a dated manifest so a later reader knows what it contains and what it lacks.
5. Repeat on a schedule and keep the artefact manifest with counts as proof the exit route still works, not just that it once did.

## Approval gate

Stop and get an explicit yes before losing artefacts in shutdown. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the artefact manifest with counts exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Manus's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- There is no fixed published per-task credit price, the upper credit-tier ladder is NOT VERIFIED, and continuity after the 2026 ownership disruption must not be assumed.
- Whether Manus supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is losing artefacts in shutdown; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Manus data-exports](README.md)
- [Manus overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
