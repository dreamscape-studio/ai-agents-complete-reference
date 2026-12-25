---
name: medical-patient-registration-qa
description: Audit patient registration data for duplicates, insurance errors, and missing consents.
license: MIT
---

# Medical Patient Registration QA

Category: professions / medical-admin

## When to use
Registration errors are causing claim rejections or safety risks.

## Inputs
- Registration extract
- insurance cards
- consent forms

## Steps
1. Detect duplicate records by name, date of birth, and identifier matches, queuing merges for approval
2. Verify insurance member IDs against card images, checking transposed digits
3. Check emergency contact, language preference, and consent forms are present and current
4. Flag address and phone formats that break reminder and billing systems
5. Feed error patterns back to front-desk training with anonymised examples
6. Re-audit a sample after fixes to confirm the error rate actually fell

## Outputs
QA report, merge queue, and training feedback.

## Limits and pitfalls
Record merges are irreversible and safety-critical; only authorised staff merge, after positive identity confirmation.
