---
name: banking-payment-fraud-prevention
description: Apply verification checks before sending bank payments to new or changed details.
license: MIT
---

# Payment Fraud Prevention Checks

Category: professions / banking-admin

## When to use
A payment request arrives by email or invoice with bank details.

## Inputs
- Invoice
- supplier contact
- payment policy

## Steps
1. Verify new or changed bank details by calling a known number, never the number in the request
2. Check invoice details against orders and previous payments for subtle changes
3. Apply dual authorisation above set limits with a second person reviewing evidence
4. Slow down urgent, secret, or executive-impersonation requests; urgency is the fraud signal
5. Use bank confirmation-of-payee checks where available and heed mismatch warnings
6. Train staff with real examples and log near-misses without blame

## Outputs
Verified payment with authorisation record.

## Limits and pitfalls
Authorised-push-payment fraud is rarely recoverable; verification before sending is the only reliable control.
