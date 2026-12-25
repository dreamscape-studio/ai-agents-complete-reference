# Fambot — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | **Channels and integrations** | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Fambot or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Channels and surfaces

- iOS app
- Android app
- Web
- SMS/text digest and text reply chat
- Email delivery of plan/reminders as a preference
- Push notifications

Channel availability can vary by country, platform rules and plan. Confirm your channel works before depending on it for anything time-critical, and keep a second way to reach the agent (or to act yourself) for emergencies.

## Integrations

- Current FAQ/homepage: Gmail and Google Calendar only; Apple Calendar not yet available/on roadmap; Outlook/iCloud on an early-access list
- Other official Fambot material mentions Outlook, Hotmail, Apple Calendar and WhatsApp groups — current availability NOT VERIFIED
- AI providers named: OpenAI, Anthropic, Google (Gemini); text delivery via Twilio/Linq; hosting on Microsoft Azure / Google Cloud

## Connecting safely

1. Connect one account at a time, starting with the least sensitive (calendar before email, email before payments).
2. Prefer official OAuth/sign-in flows over sharing passwords. Never paste a password or one-time code into a chat.
3. Grant the narrowest scope offered (read-only where it exists) and widen only after a week of correct behaviour.
4. Write down what you connected and when, so revoking access later takes minutes, not archaeology.
5. After connecting, run one harmless task per integration and check the result against the source app.

## If an integration misbehaves

- Disconnect it first, then diagnose; a wrong write is worse than a missed read.
- Check whether the problem is scope, expired authorisation, plan limits, or the third-party service itself.
- Reconnect only after you can explain what went wrong.
