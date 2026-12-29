# Contributor ladder and recognition

Roles here describe responsibility, not status. Nobody needs a role to
contribute: anyone can open an issue, join a discussion, or send a pull
request. The ladder exists so that review load, merge rights, and credit are
handled openly instead of by habit.

Movement between roles is based on demonstrated work in this repository, not
on counts alone. A small number of careful, verified contributions weighs
more than a large number of unverified ones. There are no automatic
promotions and no quotas; a maintainer proposes a change, the person agrees,
and the change is recorded in the recognition log described below.

## Roles

### Participant

Anyone reading, asking, or answering.

- Asks questions in Discussions with the file or workflow named.
- Adds evidence to existing threads instead of opening duplicates.
- Follows the [Code of Conduct](../CODE_OF_CONDUCT.md).

### Contributor

Anyone with a merged change, or a proposal that was accepted and implemented.

- Sends changes that follow [Contributing rules](../CONTRIBUTING.md):
  original or permissively licensed, English only, honest limits, verified
  before submitting.
- Responds to review on their own pull requests, or says clearly when they
  cannot, so the work can be picked up by someone else.
- Is credited as described under Recognition below.

### Reviewer

A contributor trusted to review other people's work in an area they know.

- Reviews against the checklist in [Reviewing](REVIEWING.md), with the same
  standard for every author.
- Approves only what they actually checked; "looks fine" is not a review.
- Does not approve their own pull requests.
- Is listed as a code owner for the paths they review, once the repository
  owners agree the scope. Until then, `.github/CODEOWNERS` routes review to
  the repository owners.

### Maintainer

A reviewer trusted with the health of the whole repository.

- Merges pull requests, triages issues and discussions, and closes or
  redirects duplicates with a pointer to the surviving thread.
- Enforces the Code of Conduct and the licence and privacy rules.
- Keeps indexes, counts, and the changelog consistent when items are added
  or removed, and runs the repository checks before merging.
- Handles security and conduct reports as described in
  [SECURITY.md](../SECURITY.md) and [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md).

## How someone moves up

1. The work is visible: merged pull requests, reviews, or triage help that
   others can point to.
2. A maintainer proposes the new role in a discussion or issue, naming the
   evidence. The person can decline; declining changes nothing else.
3. For reviewer and maintainer roles, the scope is written down (which paths
   or which duties) before any access changes.
4. The change is added to the recognition log in the same change that updates
   `.github/CODEOWNERS`, if code ownership changes.

Stepping back is normal and needs no justification. A reviewer or maintainer
who no longer has time says so, their code-owner entries are removed, and
their past work stays credited. Inactivity is handled the same way: a
maintainer asks, and if there is no answer, the role is retired without
penalty and can be restored later by the same process.

## Recognition

Credit is opt-in and factual. Nobody is listed under a name they did not
choose, and nobody is credited for work they did not do.

- **In the change itself.** Merged pull requests keep their author. Collected
  material records source, author, and licence in the file header and in
  [ATTRIBUTION.md](../ATTRIBUTION.md), as the contributing rules require.
- **In release notes.** When a release is prepared, merged contributions
  since the previous release are named by the GitHub username the author
  used, grouped by kind of work (new content, corrections, review, triage,
  translation) rather than ranked.
- **In the recognition log.** Role changes and sustained help that does not
  show up as a merged change - reviewing, triage, answering questions,
  verifying claims against sources - are recorded in a log entry proposed in
  a pull request, so the record itself is reviewed.

A log entry uses this shape, with real values only:

```text
- Username: <github-username>
  Role or help: <reviewer for skills/ | triage | UI translation, language name>
  Evidence: <links to merged pull requests, reviews, or threads>
  Since: <date the role or help started, as recorded in the linked evidence>
```

Rules for the log:

- Evidence links are required. An entry without links is not merged.
- No rankings, scores, or counts of people. The log records who did what,
  not who did most.
- Anyone can ask for their entry to be corrected or removed, and that
  request is honoured without argument.
- Private data never goes in the log: GitHub username and public links only.

## What recognition is not

- It is not payment, employment, or a promise of either.
- It does not grant access by itself. Access follows the role process above,
  decided by the repository owners.
- It is not transferable and cannot be claimed for someone else's work.

## Recognition log

Role changes and sustained help are recorded here, in the same change that
updates the role. Entries are added by pull request; no entries yet.
