# First tasks

Starter tasks that are bounded, useful, and reviewable. Each one names where
the work goes, what "done" means, and what evidence to include. Pick one,
claim it as described below, and keep the change small: one task, one pull
request.

Before starting, read [CONTRIBUTING.md](../CONTRIBUTING.md) and the
[community guide](README.md). The rules there - original or permissively
licensed, English only, no private data, honest limits, verified before
submitting - apply to every task on this page.

## How to claim a task

1. Search issues and discussions for the file or topic first. If a thread
   exists, join it instead of opening a new one.
2. Open an issue with the matching template (Correction, New agent
   reference, New skill, UI translation, or Suggestion) and say you are
   taking it on. If an issue already exists, comment there.
3. Wait for a maintainer or reviewer to confirm the scope before doing
   large work. Small corrections do not need to wait; send the pull
   request directly.
4. If you stop, say so on the issue so someone else can pick it up. There
   is no penalty for handing a task back.

## The tasks

### Correct one outdated claim

- Where: the file that contains the claim.
- Done when: the claim is fixed or marked as not verified, with a dated
  official source linked in the pull request.
- Evidence: the source link, the date it was checked, and the exact old
  and new text.
- Good first task because: the scope is one claim, and review is mostly
  checking the source.

### Verify one worked example

- Where: an example in `examples/` or a workflow in the guides.
- Done when: you followed the steps as written and either confirmed they
  work, or fixed the step that failed.
- Evidence: what you ran or clicked, in order, and what happened at each
  step. State the environment in general terms only; never paste account
  details or private material.
- Good first task because: it needs care, not prior knowledge of the
  repository.

### Add a failure mode to an existing skill

- Where: the skill folder under `skills/`, following the structure already
  used there.
- Done when: the failure mode names the symptom, the cause, how to detect
  it, and how to recover, without claiming behaviour you did not observe.
- Evidence: how you produced or observed the failure, or a dated source
  that documents it.
- Good first task because: one section, in a structure that already exists.

### Deepen one agent reference section

- Where: one section of one agent under `agents/`, for example pricing and
  limits, channels and integrations, or safety and privacy.
- Done when: the section matches current official sources, prices and
  limits carry a checked date, and anything unconfirmed is marked as not
  verified.
- Evidence: the official source links and the date checked.
- Good first task because: the structure is fixed; the work is checking
  facts against sources.

### Propose a new agent reference

- Where: start with the New agent reference issue template; the reference
  itself goes under `agents/` only after the proposal is accepted.
- Done when: the proposal names the product, its official sources, what it
  can and cannot do, and how it differs from agents already covered.
- Evidence: official source links. Vendor claims are labelled as vendor
  claims, not as tested facts.
- Good first task because: the proposal is small, and it prevents a large
  reference being built for a product that does not fit the scope.

### Propose or write a skill

- Where: start with the New skill issue template; accepted skills live in a
  new folder with a `SKILL.md` under `skills/<category>/`.
- Done when: the skill states who it helps, when to use it, the steps, its
  limits, and at least one failure mode. Collected skills record source,
  author, and licence.
- Evidence: an example you actually ran through the skill, with the result.
- Good first task because: a skill is self-contained and its example proves
  it works.

### Translate or fix site interface strings

- Where: `site/i18n.js`. Interface labels only; reference content stays
  English.
- Done when: every string for the language is translated or explicitly
  left in English with a note, placeholders and markup inside strings are
  preserved, and the site still loads with that language selected.
- Evidence: the language, whether you are a native or fluent speaker, and
  how you checked the result in the rendered site.
- Good first task because: the string set is bounded and the check is
  visual.

### Fix links, headings, or index entries

- Where: the file with the broken link or missing index entry.
- Done when: internal links resolve, headings describe their sections, and
  any index that should list the item does.
- Evidence: the repository check output, as listed in
  [CONTRIBUTING.md](../CONTRIBUTING.md), showing the fix passes.
- Good first task because: the check tells you when you are done.

## What not to pick as a first task

- Restructuring folders, renaming categories, or reformatting many files.
  These create review load out of proportion to their value and need a
  maintainer decision first.
- Adding collected content whose licence you have not confirmed. Confirm
  the licence in the proposal, before writing anything.
- Anything involving accounts, publishing, spending, or other people's
  data. Those decisions belong to the repository owners.
