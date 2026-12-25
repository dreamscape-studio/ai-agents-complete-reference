# Ship a small web feature with tests

> Category: Development. Part of the unofficial Muse reference — worked examples. Availability of any capability varies by plan, region, connected accounts, and permissions. Adapt every prompt with your real details, and keep a human check before anything is sent, published, paid, or signed.

## Scenario

A solo developer adds password-reset email to an existing web app without breaking login. The workflow forces a testable definition of done, a small slice, and evidence before merge.

## Inputs to prepare

- Repository with the current auth code and test suite
- Product note: reset links expire in 60 minutes, single use
- Email provider already configured in staging

## Workflow

### Step 1

Prompt:

> Plan this feature: riskiest unknown first, smallest working slice, acceptance tests for expiry and single use.

Expected output: A slice plan: token generation and storage first, email sending second, UI last; acceptance checks listed per slice.

### Step 2

Prompt:

> Implement slice one with tests. Show the tests failing before the fix and passing after.

Expected output: Token module plus tests covering expiry, reuse, and tampered tokens, with run output.

### Step 3

Prompt:

> Review the full diff for security issues: token entropy, timing leaks, account enumeration in responses.

Expected output: Review findings ranked by severity with exact lines and suggested fixes.

### Step 4

Prompt:

> Update API docs and changelog, then prepare the merge summary with passed, failed, and not-run checks separated.

Expected output: Docs diff plus a merge summary that honestly lists real-email delivery as not tested outside staging.

## Verification checklist

- [ ] Run the full test suite and read the output yourself
- [ ] Request a reset for a test account in staging and use the link twice; second use must fail
- [ ] Confirm expired-token behaviour by backdating a token in the test database

## Limits and approvals

- Production email deliverability and abuse rate-limiting need their own checks
- Security-sensitive flows deserve qualified human review before release

## Variations

- Mobile app variant: deep links instead of web URLs, plus store review notes
- Team variant: reviewer is not the executor, merge gate requires green CI

---

[Back to the examples index](README.md)
