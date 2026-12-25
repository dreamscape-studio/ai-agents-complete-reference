# Deployment Checklist Template

Source: original
Author: ai-agents-complete-reference contributors
Licence: MIT

Category: development / delivery

## Purpose

Deploy safely with pre-checks, steps, and verification.

## When to Use

For every production deployment.

## Template

Copy this section, replace every `[bracketed placeholder]`, and delete rows that do not apply.

### 1. Change summary

[version and scope]

### 2. Pre-checks

[backups, flags, approvals]

### 3. Deployment steps

[ordered commands]

### 4. Smoke tests

[critical flows]

### 5. Monitoring watch

[dashboards and duration]

### 6. Rollback trigger

[metric or error]

### 7. Announcement

[channels notified]

## Example / Filling Guidance

Guidance: decide the rollback trigger before deploying, while everyone is calm.

## Quality Checklist

- [ ] Every `[bracketed placeholder]` is replaced or deliberately removed
- [ ] "Change summary" is complete enough for a reader with no prior context
- [ ] "Announcement" names a clear owner, date, or next step where relevant
- [ ] Commands, versions, and paths are exact and copy-pasteable
- [ ] Secrets, tokens, and private data are absent
- [ ] Spelling of names, numbers, and links was checked against the source
