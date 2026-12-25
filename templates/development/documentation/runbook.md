# Runbook Template

Source: original
Author: ai-agents-complete-reference contributors
Licence: MIT

Category: development / documentation

## Purpose

Give on-call engineers exact steps for a known operational task.

## When to Use

For recurring ops tasks and alerts.

## Template

Copy this section, replace every `[bracketed placeholder]`, and delete rows that do not apply.

### 1. Trigger

[alert or schedule]

### 2. Prerequisites

[access and tools]

### 3. Steps

[commands with expected output]

### 4. Verification

[how to confirm success]

### 5. Rollback

[undo steps]

### 6. Escalation

[who and when]

## Example / Filling Guidance

Guidance: include expected output after each risky command so a tired engineer can tell success from silence.

## Quality Checklist

- [ ] Every `[bracketed placeholder]` is replaced or deliberately removed
- [ ] "Trigger" is complete enough for a reader with no prior context
- [ ] "Escalation" names a clear owner, date, or next step where relevant
- [ ] Commands, versions, and paths are exact and copy-pasteable
- [ ] Secrets, tokens, and private data are absent
- [ ] Spelling of names, numbers, and links was checked against the source
