# Boardy — Code review request (coding-and-development)

[Boardy overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Boardy

Boardy is closed AI introduction service reached by message, email, and optional call; no public product API found (NOT VERIFIED as a formal statement — no official API/SDK page was found on 2026-12-25). This coding-and-development guide is written for that shape and ties directly to your brief redaction work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current brief redaction setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: you do not browse profiles or pick matches; Boardy decides fit, and the right person may not be in its network yet.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- You do not browse profiles or pick matches; Boardy decides fit, and the right person may not be in its network yet
- Daily caps on new introductions; introductions to potential customers are capped per person and that cap does not reset (official FAQ). Exact cap numbers: NOT VERIFIED (not published on pages checked)
- Paid extras exist (for example a partner model for events); third-party reports of a paid Pro tier around $100/month were NOT VERIFIED on official pages checked — see [pricing-and-limits.md](../pricing-and-limits.md)
- Vendor claims are documented claims, not independent tests.
