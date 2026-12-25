# Instinct troubleshooting: Double-booked calendar

[Instinct overview](../README.md) | [Capabilities](../capabilities.md) | [Channels and integrations](../channels-and-integrations.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Symptom

Two commitments occupy the same slot after a reschedule.

## Likely causes

- Invite updated without attendee acceptance
- Series edit created an overlap
- Timezone conversion error
- Old slot never released

## Fixes, in order

1. Identify which event has external attendees
2. Contact affected people with approved wording
3. Fix the series or exception that caused it
4. Verify the next three occurrences
5. Add acceptance tracking to the standing rule

## Prevention

Secure-first rescheduling plus named acceptances as evidence.

## Instinct-specific notes

Rescheduling appointments and reservations is a documented Instinct capability, and calendar connection is documented. The main risk is a silent double-booking or a change the other party never accepted, so require before/after times with timezone and evidence the counterparty agreed.


---

[Back to troubleshooting index](../troubleshooting/README.md) | [Instinct overview](../README.md)
