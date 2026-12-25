# Feature Flag Plan Template

Source: original
Author: ai-agents-complete-reference contributors
Licence: MIT

Category: development / delivery

## Purpose

Roll out a feature behind a flag with stages and cleanup.

## When to Use

When releasing risky or gradual changes.

## Template

Copy this section, replace every `[bracketed placeholder]`, and delete rows that do not apply.

### 1. Flag name and owner

[who controls it]

### 2. Default state

[off until staged]

### 3. Rollout stages

[percentages and criteria]

### 4. Kill switch

[how fast it disables]

### 5. Metrics watched

[success and harm]

### 6. Cleanup date

[flag removal task]

## Example / Filling Guidance

Example: 5 percent internal, then 25 percent, each stage gated on error rate.

## Quality Checklist

- [ ] Every `[bracketed placeholder]` is replaced or deliberately removed
- [ ] "Flag name and owner" is complete enough for a reader with no prior context
- [ ] "Cleanup date" names a clear owner, date, or next step where relevant
- [ ] Commands, versions, and paths are exact and copy-pasteable
- [ ] Secrets, tokens, and private data are absent
- [ ] Spelling of names, numbers, and links was checked against the source
