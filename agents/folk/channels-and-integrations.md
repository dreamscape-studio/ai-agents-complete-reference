# Folk — Channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

**Channels and integrations** | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Folk, Nozomio Labs, or Nozomio, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. This section is original writing under the repository MIT licence; no vendor text is copied.


## Channels — official (current, checked 2026-12-25)

| Channel | Notes |
|---|---|
| iOS app | Full experience: character chats in separate threads, calls, settings, account deletion |
| Web | Start at folk.com; character chat can begin before an account at the character web entry named in the FAQ |
| iMessage | Text Folk like a contact; a character takes over the thread you are in |
| Telegram | Listed in the FAQ; privacy policy mentions Telegram details if you use it |
| WhatsApp | Listed in the FAQ; earlier reporting said rollout varied by region — current regional availability NOT VERIFIED |

Older material also mentioned Discord, and some listings said Signal was coming
soon. Neither is in the current FAQ channel list, so both are NOT VERIFIED as
current channels. SMS is not listed in the current FAQ.

Channel choice guidance:

- Pick the app you already open most; proactive value dies in a muted thread.
- Keep one primary thread for tasks and routines so memory and approvals stay
  in one place.
- Remember character takeover: in messaging channels the character replaces
  the assistant persona in that thread, unlike the app's separate chats.
- In group conversations, assume anything Folk says is visible to the group;
  keep private memory, money, and health details out.

## Integrations — official (current)

The FAQ names Gmail, Google Calendar, Drive, and Notion as examples of services
you can connect from your account, disconnect later, with availability and
permissions depending on the service. The privacy policy adds:

- Connected apps store the secure key that lets Folk act for you, plus what you
  allowed; disconnecting revokes access immediately and turns off powered
  alerts. Already-saved emails, files, and notes remain until you delete them
  or your account.
- Google connections can be read-only, so Folk can see but never send, edit, or
  delete. Every connected account shows its permissions in settings.
- Optional bank linking through Plaid is read-only (balances and transactions)
  and cannot move money; unlinking removes the synced copy.
- GitHub is named as an example connected app in the privacy policy.

Reported earlier in 2026 (NOT VERIFIED as current catalogue): Outlook email,
Strava, Canvas, MCP-compatible tools, bring-your-own API keys for model
providers kept in the private sandbox, meeting joining/notetaking, and Crew
coordination between friends' Folk agents with approvals. Verify inside your
own account settings before relying on any of these.

## Integration safety pattern

1. Connect one service at a time, read-only first where offered.
2. Run a harmless read task ("summarise today's calendar") before any write.
3. Set an approval rule for sends, edits, bookings, and purchases.
4. Review connected accounts monthly; disconnect what you no longer use.
5. After disconnecting, remember saved artefacts may persist until deleted.

## Private cloud computer / sandbox

Privacy policy: Folk runs on hosted agent servers and, for some accounts, a
dedicated cloud sandbox; account data is isolated by user; temporary computers
may be used for tasks. Earlier marketing described every user getting their own
private cloud computer for browsing, code, and background work. Whether every
new free account receives a dedicated sandbox today is NOT VERIFIED.
