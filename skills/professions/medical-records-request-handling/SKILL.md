---
name: medical-records-request-handling
description: Process patient records requests with identity checks, consent, and redaction workflow.
license: MIT
---

# Medical Records Request Handling

Category: professions / medical-admin

## When to use
A patient, insurer, or lawyer requests copies of medical records.

## Inputs
- Request form
- ID
- consent
- record set

## Steps
1. Verify requester identity and legal basis (patient access, consent, court order) before searching records
2. Log the request date and statutory response deadline in the requests register
3. Gather records from every system (EHR, scans, lab portal, paper archive) and list sources checked
4. Route the set for clinician review of third-party information and legally exempt material
5. Redact only what the reviewer directs, keeping an unredacted master and a redaction log
6. Send via the approved secure channel and record dispatch date and method

## Outputs
Released record set, redaction log, and register entry closed.

## Limits and pitfalls
Never release records on verbal requests or to unverified addresses. Follow local health-privacy law; when unsure, escalate to the privacy officer.
