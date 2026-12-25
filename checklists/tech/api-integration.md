# API Integration Checklist

**When to use:** Before building against a third-party API.

## Understand the contract

- [ ] Read authentication, rate limits and error formats in current docs
- [ ] Confirm pricing tiers and what counts as a billable call
- [ ] Check data retention, region and privacy terms
- [ ] Identify sandbox or test mode and its differences from production

## Build defensively

- [ ] Store keys in a secrets manager, never in code or chat
- [ ] Handle timeouts, retries with backoff and duplicate submissions
- [ ] Log request identifiers without logging personal data
- [ ] Design behaviour when the API is down or slow

## Verify

- [ ] Test error cases: expired token, rate limit, malformed response
- [ ] Confirm webhooks verify signatures and handle replays
- [ ] Monitor usage against quota with alerts before limits bite
- [ ] Document the integration for the next maintainer

## Common pitfalls

- Keys committed to a public repository
- Retries that double-charge customers
- Building against documentation examples without testing errors

## Sign-off

Completed by: ____________________  Date: ____________________  Next review: ____________________
