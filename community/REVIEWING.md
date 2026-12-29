# Reviewing

Review here protects three things: correctness, licence and privacy, and
honest limits. A review that checks those is useful even when it is short.
A long review that checks none of them is not.

This page is for reviewers and for authors who want to know what will be
asked of them. The rules being enforced are in
[CONTRIBUTING.md](../CONTRIBUTING.md); this page does not add new rules, it
explains how the existing ones are checked.

## Before reviewing

- Read the linked issue or discussion first. If the change does not match
  what was proposed, say so before reviewing details.
- Check that the author states what they verified. If nothing was verified,
  ask for verification before spending review time on wording.
- Review the change that is actually in the diff, not the change described
  in the title. Titles drift; diffs do not.

## The checklist

Work through these in order. The first groups are blocking: a failure there
means the change cannot merge as-is, however good the rest is.

### Licence and privacy (blocking)

- [ ] Original work, or collected material under MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, CC-BY-4.0 with attribution, or
      CC0, with source, author, and licence in the file header and in
      `ATTRIBUTION.md`.
- [ ] No copied protected text, no internal material, no unclear licence.
- [ ] No private data: no other people's names or accounts, no invite or
      referral links, no keys or tokens, no private project files.
- [ ] Product names are used factually, with no implied affiliation.

### Correctness and honesty (blocking)

- [ ] Capability claims state their limits. Nothing is presented as working
      that was not tried.
- [ ] Every number has a source and a date, or is removed. Prices, limits,
      and quotas are dated snapshots, never timeless facts.
- [ ] Unconfirmed claims are marked as not verified, or removed.
- [ ] Examples, skills, and scripts were actually run or tried by the
      author, and the result is stated in the pull request.
- [ ] Scripts are offline, read-only by default, standard library only
      (Python) or plain Bash, and never request, print, or store secrets.

### Consistency (blocking for structural changes)

- [ ] English only, except site interface strings in `site/i18n.js`.
- [ ] Headings are clear and internal links resolve.
- [ ] If items were added or removed, the matching index, the README counts,
      and `CHANGELOG.md` are updated in the same pull request.
- [ ] New agent references follow the structure of an existing agent
      reference; new skills follow the structure of an existing skill.
- [ ] The repository checks pass, as listed in
      [CONTRIBUTING.md](../CONTRIBUTING.md), and
      `python3 community/health_check.py` passes when community files or
      templates changed.

### Clarity (non-blocking, still worth saying)

- [ ] A reader who lands on the page cold can tell what it is for, who it
      helps, and what it cannot do.
- [ ] Steps are in the order a person would actually do them.
- [ ] Duplication with an existing page is linked instead of repeated.

## How to write the review

- Separate blocking findings from suggestions, and label them. Authors
  should never have to guess which comments must be addressed.
- Point at the file and line, quote the claim, and say what evidence would
  settle it. "This limit needs a dated source" is actionable; "this seems
  off" is not.
- Critique the content, not the person, per the
  [Code of Conduct](../CODE_OF_CONDUCT.md).
- If you checked something yourself - ran the script, opened the source,
  followed the steps - say what you ran and what happened. That turns your
  approval into evidence.
- Approve only what you checked. If you reviewed the text but not the
  script, say so in the approval so a second reviewer knows what remains.
- Do not approve your own pull request. Ask another reviewer, or a
  maintainer if none is available.

## How authors respond

- Address blocking findings, or explain with evidence why the finding does
  not apply. Silence is treated as "not addressed yet", not as agreement.
- Push fixes as new commits and reply to each thread saying what changed.
  Resolving a thread without a change or an explanation reopens it.
- If you run out of time, say so on the pull request. The work can be
  picked up by someone else with credit kept, which is better than a stale
  pull request nobody may touch.
- Disagreement about facts is settled by sources, not by seniority. Bring
  the dated official source, or mark the claim as not verified.

## Proposals, not just pull requests

Issues and discussions get the same standard in lighter form:

- A new agent or skill proposal needs its official sources, its limits, and
  its licence position before anyone is asked to build it. The issue
  templates ask for these; an empty answer is a reason to ask, not to
  reject outright.
- A correction needs the file, the current text, the correct text, and a
  source. With those, it is usually merged as written.
- Duplicates are closed with a link to the surviving thread, and any new
  evidence is moved there by its author.
