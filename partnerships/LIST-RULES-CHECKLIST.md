# List-rules checklist

Filled for every list evaluated, before any submission. Rules are
paraphrased from each list's CONTRIBUTING.md / README as read on
2026-12-25; re-read them before acting, they change. Verdicts use our
measured status that day: repository created 2026-12-25, 0 stars,
MIT, English, actively maintained (v12.0.0).

## Blank checklist (copy per list)

```markdown
### owner/list — VERDICT (submit / defer / exclude)
- [ ] Rules source read (CONTRIBUTING.md / README section, date):
- [ ] Scope fit: does a reference/skills collection belong, and in which section?
- [ ] Traction gate: stars / age / adoption required vs ours:
- [ ] Self-submission: allowed? disclosure required? issue-first or PR?
- [ ] Format: exact line format, placement (alphabetical?), description length:
- [ ] Anti-blast rule: parallel submissions across lists penalised?
- [ ] Duplicate check: not already listed (searched name and URL):
- [ ] Entry drafted factual, one sentence, no marketing claims:
- [ ] Logged in TRACKING-LOG.md with URL or exclusion reason:
```

## Filled evaluations (2026-12-25)

### caramaschiHG/awesome-ai-agents-2026 — SUBMITTED (PR #974, open)
- Rules source: list README/CONTRIBUTING as read by the submitting lane.
- Scope fit: Learning Resources section accepts reference material.
- Entry: one line, +1/-0, 1 file. Disclosure in PR description.
- Log: TRACKING-LOG.md.

### skillmatic-ai/awesome-agent-skills — SUBMITTED (PR #326, open)
- Scope fit: Popular Collections section accepts skill collections;
  ours is a SKILL.md skill collection (count at submission not recorded in this log; current count in README).
- Entry: one line, +1/-0, 1 file. Disclosure in PR description.

### heilcheng/awesome-agent-skills — SUBMITTED (PR #905, open)
- Scope fit: Skill Collections section.
- Entry: one line, +1/-0, 1 file. Disclosure in PR description.

### jim-schwoebel/awesome_ai_agents — SUBMITTED (PR #686, open, 2026-12-25)
- Rules source: README "Contributing" (no CONTRIBUTING.md): relevance
  to AI agents (using / learning / building) and clear documentation
  (name + link + 1-sentence description). No star, age, or
  self-submission ban found.
- Scope fit: Learning > Repositories.
- Format: a list item with the name linked to its URL, a short description, and github/website links,
  inserted alphabetically (after AI Agent Crew, before AI Assistant).
- Duplicate check: name and URL absent before submission.
- Disclosure: first section of the PR description; new-repo status
  stated plainly. Diff +1/-0, 1 file.

### Zijian-Ni/awesome-ai-agents-2026 — EXCLUDED (defer until traction)
- Rules source: CONTRIBUTING.md quality gate: 100+ GitHub stars OR
  third-party adoption OR official artefact; submitter should not be
  the sole maintainer of an unknown project; parallel "blast"
  submissions across 5+ lists are declined and cross-checked.
- Ours: 0 stars, sole maintainer, 3 list PRs already open that day.
  Submitting would break the gate and the anti-blast rule.
- Revisit when: 100+ stars or documented third-party adoption.

### aloth/awesome-ai-agents — EXCLUDED (defer until traction)
- Rules source: CONTRIBUTING.md: open-source projects need commits
  within 6 months AND 100+ GitHub stars (or an established org);
  one line, alphabetical, README.md only, CI format check.
- Ours: commits yes, stars 0. Revisit at 100+ stars.

### kyrolabs/awesome-agents — EXCLUDED (defer until traction)
- Rules source: CONTRIBUTING.md: no brand-new repo without
  demonstrated traction; criteria non-negotiable, auto-closed.
- Ours: created 2026-12-25. Revisit with demonstrated traction.

### VoltAgent/awesome-agent-skills — EXCLUDED (defer until adoption)
- Rules source: README Contributing: focusing on community-adopted
  skills proven in real-world usage; do not submit newly created
  skills; quality over quantity.
- Ours: new, unproven. Revisit with community adoption evidence.

### slavakurilyak/awesome-ai-agents — EXCLUDED (scope mismatch)
- Rules source: CONTRIBUTING.md: no star minimum, but entries are
  agent projects; submitters must state "what agent behavior it
  provides"; categories (awesome-categories.yaml) are agent/framework
  kinds with no reference/resources category; founder submissions go
  through a project-submission issue first; AI-use disclosure required.
- Ours: a reference and skills library, not an agent with behaviour.
  No honest category exists today. Revisit if a resources category
  opens; then use the issue path with AI disclosure.

### e2b-dev/awesome-ai-agents — EXCLUDED (scope mismatch)
- Rules source: README only, no CONTRIBUTING.md; the list catalogues
  agent products/frameworks, with no learning/resources section.
- Ours: a reference, not an agent product. No honest placement.

### kodustech/awesome-agent-skills — EXCLUDED (scope mismatch)
- Rules source: README links a CONTRIBUTING.md that does not exist in
  the repo (README.md only); entries are individual software-
  engineering skills in category tables, no collections section.
- Ours: a large skill collection (count at evaluation not recorded here); listing the whole repo as one skill
  would misrepresent it. Revisit if a collections section appears.

### ai-boost/awesome-prompts — EXCLUDED (no honest placement)
- Rules source: no contributing guide found; README entries are
  individual prompts and established, evidence-backed frameworks/
  collections with star counts.
- Ours: new collection, 0 stars; no collections-submission path.
  Revisit with traction and a documented contribution path.

### libukai/awesome-agent-skills, JackyST0/awesome-agent-skills — DEFERRED
- Chinese-language guides/lists. Our content is English-only and we
  will not submit a description we cannot maintain in the list's
  language. Revisit only with a maintainer-approved English entry.
