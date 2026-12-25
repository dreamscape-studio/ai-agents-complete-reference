# QA Sign Off Template

Source: original
Author: ai-agents-complete-reference contributors
Licence: MIT

Category: development / quality

## Purpose

Record that testing is complete with evidence and known issues.

## When to Use

Before releasing to production.

## Template

Copy this section, replace every `[bracketed placeholder]`, and delete rows that do not apply.

### 1. Build tested

[version and commit]

### 2. Scope covered

[areas and platforms]

### 3. Results summary

[pass, fail, blocked counts]

### 4. Known issues

[severity and workaround]

### 5. Regression status

[suite results]

### 6. Recommendation

[ship or hold with reason]

### 7. Sign-off names

[QA and product]

## Example / Filling Guidance

Guidance: 'tested' without a build number is unverifiable. Always pin the build.

## Quality Checklist

- [ ] Every `[bracketed placeholder]` is replaced or deliberately removed
- [ ] "Build tested" is complete enough for a reader with no prior context
- [ ] "Sign-off names" names a clear owner, date, or next step where relevant
- [ ] Commands, versions, and paths are exact and copy-pasteable
- [ ] Secrets, tokens, and private data are absent
- [ ] Spelling of names, numbers, and links was checked against the source
