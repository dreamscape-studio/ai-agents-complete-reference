# API Documentation Template

Source: original
Author: ai-agents-complete-reference contributors
Licence: MIT

## Purpose

Document one endpoint completely: request, response, errors, and example.

## How to Use

1. Copy this file and replace every `[bracketed placeholder]`.
2. Delete sections that do not apply; keep the structure that remains.
3. Review names, dates, numbers, and links before sharing.

## Endpoint

`[GET] /api/v1/[resource]`

Purpose: [One sentence]
Auth: [Bearer token / API key / none]

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| [id] | path | string | yes | [ ] |
| [limit] | query | integer | no | Default [20], max [100] |

## Request Example

```bash
curl -H "Authorization: Bearer <token>" https://example.com/api/v1/[resource]
```

## Response Example

```json
{
  "id": "123",
  "name": "Example"
}
```

## Errors

| Status | Code | Meaning |
|---|---|---|
| 400 | [invalid_input] | [ ] |
| 401 | [unauthorized] | [ ] |
| 404 | [not_found] | [ ] |

## Notes

Rate limit: [ ]
Pagination: [ ]
Versioning / deprecation: [ ]

## Checklist

- [ ] Placeholders replaced
- [ ] Facts and numbers checked
- [ ] Clear next step or owner named
