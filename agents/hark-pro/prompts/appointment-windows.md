# Appointment booking windows

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Copy-ready prompt
```text
Book [service] at [provider/area] in one of these windows: [windows]. If only unsuitable slots exist, report the three closest and stop. After booking send confirmation reference, timezone-explicit time, cancellation terms, and add a calendar block with travel buffer.
```

## When to use it
Booking chain completed end to end.

## Before sending
- Replace every bracketed field; delete options that do not apply rather than leaving ambiguity.
- Confirm the budget ceiling, dates with timezone, and stop point match your standing rules.
- If the task involves a first-time merchant, recipient or account, keep the approval gate even if similar tasks were approved before.

## Watch out
Confirm branch as well as time.

## After Hark replies
Check the evidence against the source, log cost and outcome in your weekly review, and feed corrections back into memory or standing rules immediately.

[All Hark Pro prompts](README.md) | [Overview](../README.md)
