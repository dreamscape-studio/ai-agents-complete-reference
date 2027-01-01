# Big-AGI — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-01. Not affiliated with Big-AGI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Trust boundary

- No passwords, one-time codes, card numbers or identity documents in chat or connected tools.
- Other people's private data stays out unless they consented.
- Spending, sending in your name, deleting data or changing accounts waits for your explicit yes; silence is not approval.
- Keep your own export/backup so leaving Big-AGI never means losing your data.

## Documented limits that affect safety

- Approval caution: before self-hosting for a team, update to v2.2.0 or later and rotate any server-side vendor keys used on versions before 2.1.2, per the project's own security advisory GHSA-ch4v-7g48-395f
- Free software, paid inference: every hosted model call is billed to your own provider keys, and Beam multiplies that cost by the number of models compared
- Self-hosting means you own updates, backups, access control and key storage; there is no managed safety net on the open tier
- Hosted sync and storage are Pro features; the free hosted tier is local to one browser/device (exact free-tier limits NOT VERIFIED)
- Feature depth varies sharply by provider and model; search, voice, image and reasoning support must be checked per model, not assumed
