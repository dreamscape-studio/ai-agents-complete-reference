# Migration Plan Template

Source: original
Author: ai-agents-complete-reference contributors
Licence: MIT

Category: development / planning

## Purpose

Move data or systems safely with rehearsal and verification.

## When to Use

For database, platform, or vendor migrations.

## Template

Copy this section, replace every `[bracketed placeholder]`, and delete rows that do not apply.

### 1. Source and target

[versions and sizes]

### 2. Approach

[big bang or incremental]

### 3. Rehearsal

[dry run on a copy]

### 4. Cutover window

[downtime and comms]

### 5. Verification

[counts, checksums, spot checks]

### 6. Rollback

[point of no return stated]

## Example / Filling Guidance

Example: row counts and checksums compared per table before traffic switches.

## Quality Checklist

- [ ] Every `[bracketed placeholder]` is replaced or deliberately removed
- [ ] "Source and target" is complete enough for a reader with no prior context
- [ ] "Rollback" names a clear owner, date, or next step where relevant
- [ ] Commands, versions, and paths are exact and copy-pasteable
- [ ] Secrets, tokens, and private data are absent
- [ ] Spelling of names, numbers, and links was checked against the source
