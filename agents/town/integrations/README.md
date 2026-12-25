# Town — integrations

[Town overview](../README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with Town or its maker. Unconfirmed items are marked NOT VERIFIED.

How each documented connection or channel should be scoped, tested and revoked.

## Index (12 items)

- [Google Workspace scope for Town](google-workspace-scope-town.md) — Mail and calendar access should match the job
- [Microsoft 365 scope for Town](microsoft-365-scope-town.md) — Outlook and calendar access needs the same discipline
- [Slack delegation scope for Town](slack-delegation-scope.md) — Slack requests should not bypass approval gates
- [GitHub digest scope for Town](github-digest-scope.md) — Engineering digests need read access, not write
- [Linear hygiene scope for Town](linear-hygiene-scope.md) — Ticket hygiene proposals need owner approval
- [CRM update scope for Town](crm-update-scope.md) — CRM writes affect forecasts and commissions
- [Drive document scope for Town](drive-document-scope-town.md) — Document finding needs boundaries
- [WhatsApp and Telegram alert scope for Town](whatsapp-telegram-alert-scope.md) — Alerts belong on chat; work mail does not
- [Town MCP scope for outside agents](town-mcp-outside-agent-scope.md) — Outside agents accessing Town need least privilege
- [Assistant-to-assistant collaboration scope](assistant-to-assistant-scope.md) — Townies scheduling with each other need rules
- [Person-research scope and caps with Town](person-research-scope.md) — Research lookups are capped and can match wrong people
- [Calendar sharing scope for Town scheduling](calendar-sharing-scope-town.md) — Availability sharing should not expose event details

Grounding: Town is documented as a hosted work assistant, one Townie per user with its own @town.com email address, connecting to mail, calendar and work tools for triage, briefings, scheduling, document finding, web search, follow-up tracking, recurring routines, person research within plan caps, assistant-to-assistant collaboration on Pro and above, and Town MCP access for outside agents on paid plans. Per-task credit cost is not published in sources checked 2026-12-25, so real monthly cost must be measured in your account; no self-hosted option is documented, and sign-in is documented mainly via Google/Microsoft accounts.
