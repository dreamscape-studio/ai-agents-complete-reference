---
name: file-upload-handling
description: "Use when: User uploads risk security holes, storage bloat, and broken processing."
license: MIT
---

# File Upload Handling

## When to use

User uploads risk security holes, storage bloat, and broken processing.

## Inputs

File types/sizes; storage backend; processing needs.

## Steps

1. Validate type by content sniffing, not extension
2. Enforce size limits before full upload completes
3. Store outside web root with generated names
4. Scan and process asynchronously; report status
5. Set retention and orphan cleanup policy

## Output

Safe upload pipeline with async processing.

## Quality checks

- Content-type verified
- generated names
- orphan cleanup scheduled

## Limits

Never serve uploaded files from your main domain unsanitized.
