# Community guide

This repository is an unofficial, volunteer-maintained reference. It is not
affiliated with Meta, and it cannot help with Muse accounts, subscriptions,
billing, or product bugs. For those, use the official product channels,
starting at https://muse.ai .

This folder explains how people take part here: where to ask, how to propose
work, how review happens, and how contributors are recognised. The binding
rules live in the repository root and are not repeated as a second copy here:

- [Contributing rules](../CONTRIBUTING.md) - licence, privacy, English-only,
  honest limits, and the checks to run before a pull request.
- [Code of Conduct](../CODE_OF_CONDUCT.md) - expected behaviour and
  enforcement.
- [Support](../SUPPORT.md) - where each kind of question belongs.
- [Security policy](../SECURITY.md) - how to report a security problem
  without posting secrets.

## Where to go

| You want to | Go to |
|---|---|
| Ask how something works, or whether a workflow is possible | GitHub Discussions, Q&A category |
| Float an idea before writing anything | GitHub Discussions, Ideas category |
| Show a workflow, skill, or result you built from this reference | GitHub Discussions, Show and tell category |
| Report something broken | Issue template: Bug report |
| Fix a wrong or outdated claim | Issue template: Correction |
| Propose a personal agent reference that is not covered yet | Issue template: New agent reference |
| Propose a skill | Issue template: New skill |
| Translate or fix the site interface strings | Issue template: UI translation |
| Report a security problem | [Security policy](../SECURITY.md), never a public post with secret values |
| Report conduct problems | [Code of Conduct](../CODE_OF_CONDUCT.md) enforcement section |

Discussion and issue forms are in `.github/DISCUSSION_TEMPLATE/` and
`.github/ISSUE_TEMPLATE/`; GitHub shows them automatically when Discussions
and Issues are enabled for the repository.

## The short version of taking part

1. Search existing issues and discussions before opening a new one. If your
   point already exists, add your evidence there instead of starting a
   duplicate thread.
2. Name the exact file and section you mean. "The pricing page is wrong"
   cannot be acted on; a file path plus the sentence can.
3. State what you verified and how. A dated official source, a command you
   ran, or an example you tried is evidence. A guess is labelled as a guess.
4. Keep private data out. No names or accounts of other people, no invite or
   referral links, no keys, no private project material.
5. Content is English only. The one exception is the site interface strings
   in `site/i18n.js`, which are translations of interface labels; the
   reference content itself stays English.
6. Original work, or collected material under a clear permissive licence
   (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, CC0, or CC-BY-4.0 with attribution) with source, author, and licence recorded.
   Unclear licence means it does not go in.

## In this folder

- [Contributor ladder and recognition](CONTRIBUTOR-LADDER.md) - the roles,
  what each role does, how people move between them, and how work is
  credited.
- [Reviewing](REVIEWING.md) - how pull requests and proposals are reviewed,
  what reviewers check, and how to respond to review.
- [First tasks](FIRST-TASKS.md) - bounded starter tasks with acceptance
  criteria, and how to claim one.
- `health_check.py` - a read-only, offline check that the community files,
  templates, and code owners are present and consistent. Run it from the
  repository root:

  ```bash
  python3 community/health_check.py
  ```

  Its tests live next to it in `test_health_check.py` and run with the
  standard library only:

  ```bash
  python3 -m unittest community.test_health_check
  ```

  If that module form is not available in your checkout, run the test file
  directly: `python3 community/test_health_check.py`.

## What this community does not do

- It does not provide account, billing, or product support.
- It does not publish referral or invite links, and it does not accept
  contributions whose purpose is promotion.
- It does not accept copied protected text, internal material, or content
  with an unclear licence, however useful it looks.
- It does not state capability claims without their limits, and it does not
  publish numbers without a source and a date.
