# Database Change Request Template

Source: original
Author: ai-agents-complete-reference contributors
Licence: MIT

Category: development / delivery

## Purpose

Request a schema or data change with review and rollback.

## When to Use

For production database changes.

## Template

Copy this section, replace every `[bracketed placeholder]`, and delete rows that do not apply.

### 1. Change description

[tables and columns]

### 2. Reason

[feature or fix driving it]

### 3. Migration script

[reviewed link]

### 4. Backward compatibility

[old code behavior]

### 5. Backfill plan

[volume and batches]

### 6. Rollback

[script or restore point]

### 7. Timing

[window and locks expected]

## Example / Filling Guidance

Guidance: state lock behavior explicitly. A surprise table lock is an outage with paperwork.

## Quality Checklist

- [ ] Every `[bracketed placeholder]` is replaced or deliberately removed
- [ ] "Change description" is complete enough for a reader with no prior context
- [ ] "Timing" names a clear owner, date, or next step where relevant
- [ ] Commands, versions, and paths are exact and copy-pasteable
- [ ] Secrets, tokens, and private data are absent
- [ ] Spelling of names, numbers, and links was checked against the source
