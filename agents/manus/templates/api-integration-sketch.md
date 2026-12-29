# Template: API integration sketch

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## Use

For programmatic task control. Manus works autonomously over many steps, so the value of
this template is that it forces the decisions an autonomous run would otherwise
make silently: scope, credit ceiling, approval gates and evidence of done.

## Template

```text
Submission:
Idempotency key:
Status polling or callback:
Error classes:
Retry rule:
Per-task credit accounting:
NOT VERIFIED behaviours to test.:
```

## Filling guidance

- **Submission** - fill this before delegating; blank fields become assumptions Manus makes on your behalf.
- **idempotency key** - fill this before delegating; blank fields become assumptions Manus makes on your behalf.
- **status polling or callback** - fill this before delegating; blank fields become assumptions Manus makes on your behalf.
- **error classes** - fill this before delegating; blank fields become assumptions Manus makes on your behalf.
- Keep figures honest: credit ceilings from your own past runs, dates with
  timezones, and NOT VERIFIED written wherever a claim could not be confirmed.
- Name forbidden actions explicitly. Silence is read as permission by an
  agent optimising for completion.

## Completion check

Every field is filled with measured figures or an explicit NOT VERIFIED, and the sheet is filed with the deliverable. File the completed template with the deliverable
so a later reviewer can see what was asked, not only what arrived.

## Related

- [Manus overview](../README.md)
- [More Manus templates](README.md)
- [Checklists](../checklists.md)

## Fill-in template

| Field | Your entry |
|---|---|
| Task | api integration sketch |
| Goal in one sentence |  |
| Deadline |  |
| Budget / time ceiling |  |
| Inputs provided |  |
| Must never happen without my yes |  |
| Evidence of done |  |
| Review date and owner |  |
