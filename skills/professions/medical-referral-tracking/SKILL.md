---
name: medical-referral-tracking
description: Track outbound referrals until the appointment happens and the report returns.
license: MIT
---

# Medical Referral Tracking

Category: professions / medical-admin

## When to use
Patients are referred to specialists or diagnostics and must not be lost to follow-up.

## Inputs
- Referral orders
- specialist directory
- urgency flags

## Steps
1. Log each referral with destination, urgency, and date sent, and confirm receipt by the receiving office
2. Chase unscheduled referrals at intervals matched to urgency, documenting each contact
3. Notify patients of appointment details and preparation once booked
4. Track whether the consultation report returned and file it to the chart with clinician notification
5. Escalate overdue urgent referrals to the ordering clinician the same day
6. Close the loop only when the report is reviewed, not when the appointment is booked

## Outputs
Referral register with closed-loop status and escalation log.

## Limits and pitfalls
Tracking is administrative; if a patient reports worsening symptoms while waiting, route to clinical triage immediately.
