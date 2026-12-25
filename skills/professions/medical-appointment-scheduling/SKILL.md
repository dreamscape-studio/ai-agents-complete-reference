---
name: medical-appointment-scheduling
description: Schedule clinic appointments balancing clinician templates, room capacity, and patient needs.
license: MIT
---

# Medical Appointment Scheduling

Category: professions / medical-admin

## When to use
A clinic diary must be filled or rebooked after cancellations.

## Inputs
- Clinician templates
- room list
- waiting list
- appointment types

## Steps
1. Match appointment length to type: new, follow-up, procedure, and telehealth slots differ
2. Protect urgent-access slots in each session instead of booking the diary solid weeks ahead
3. Check interpreter, chaperone, and accessible-room needs before confirming the booking
4. Send confirmations with preparation instructions (fasting, documents, arrival time) in plain language
5. Work the cancellation list in clinical-priority order set by clinicians, not first-come only
6. Record no-shows and late cancellations with reason codes for capacity reporting

## Outputs
Booked diary, confirmations sent, and cancellation backfill log.

## Limits and pitfalls
Scheduling is administrative; triage urgency and clinical priority decisions belong to clinicians, never to booking staff.
