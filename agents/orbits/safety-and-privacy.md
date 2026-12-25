# Orbits — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | **Safety and privacy** | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## The trust boundary

Orbits sits across the household's calendars, email, group chat, lists, records and, in documented outward workflows, phone calls, service providers, web browsing, authorised account sign-in and purchases. Anything connected becomes part of Bit's working surface, and anything shared to Home becomes visible to invited members. Treat connection and visibility as decisions, not setup checkboxes.

## Documented protections (vendor statements, checked 2026-12-25)

- Proposed changes from chat and email are shown for approval before being applied, per product documentation; proactive recommendations are approved or dismissed by the user.
- Text messages are processed from registered phone numbers only; messages from unregistered numbers are stated to be neither read, stored nor processed. Opt out by removing the number in settings or texting STOP.
- Connected email/calendar content is stated not to be used to train general-purpose or foundation models; LLM subprocessors receive only data reasonably necessary for the requested function and are contractually restricted on training use.
- Personal information is stated not to be sold; sharing is limited to subprocessors/service providers, legal requirements and corporate transactions. A material-subprocessor list is available on request.
- Full payment card information is stated not to be stored by Nemus AI, Inc.; payments run through third-party providers or app stores.
- The 2026-09-16 announcement claims third-party account credentials are encrypted end to end and never stored. The mechanism is NOT VERIFIED independently; still prefer official sign-in flows and never paste passwords into chat.
- Account deletion can be requested in product controls where available or by contacting the company; deletion covers household records, stored messages, connected-account artifacts and derived AI representations, subject to legal/backup exceptions.
- Google CASA assessment completion is stated for Google user data; it is not a guarantee of absolute security.

## Documented risks and open questions

- **Approval inconsistency:** announcement language about automatic/autonomous execution conflicts with documentation and privacy language about review and approval. Assume approval is required and verify in the app before any outward action.
- **Household visibility:** Home items are shared with invited members; a misclassified private item can expose health, money, surprise or work details.
- **Children and guests:** terms require account holders to be 18+; the account holder is responsible for invited members and consents. Children should not be given account access in violation of age rules.
- **Email breadth:** household email intelligence reads authorised mail to find appointments, bills, deliveries and school changes; connecting a work or highly sensitive inbox expands exposure.
- **Outward coordination:** calls, quotes, babysitter coordination and purchases affect third parties and money; wrong details create real commitments.
- **App Store privacy labels** checked 2026-12-25 listed identifiers and usage data as possibly used to track, contact info/identifiers/usage linked to identity, and location/diagnostics not linked. Reconcile labels with the privacy policy before connecting accounts.
- Independent security audit, breach history, data-residency and exact retention periods: NOT VERIFIED.

## Household safety rules

1. Start private (You) for health, money, surprises and work; move to Home deliberately.
2. Approve proposals manually until Bit's error pattern in your household is known.
3. Never put passwords, full card numbers, government IDs or alarm codes in chat, notes or shared records.
4. Set spend ceilings and require exact totals before Instacart checkout, purchases or provider deposits.
5. Review What Bit knows, connected accounts, registered numbers and Home members monthly.
6. Keep your own copies of warranties, vet records, school dates and provider contracts outside Orbits.
7. For emergencies, medical needs or financial decisions, contact the proper service directly; Orbits is not a substitute.
