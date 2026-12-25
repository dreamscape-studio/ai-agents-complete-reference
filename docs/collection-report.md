# Collection report

What was rejected during collection, and why. Licence, quality, safety and duplicate checks were applied before anything was added.


---

# Rejected candidates - skills-a

Counting unit: one candidate skill, except aggregator/directory collections, which are counted as one candidate source each (their contents were not individually licensed here), and the bundled third-party plugins in `suhanr/next-gen-claude-skills`, counted individually (20) because each has its own author.

## Summary

| Reason | Count |
|---|---:|
| Licence or provenance | 31 |
| Quality, scope, or portability | 24 |
| Duplicate or near-duplicate | 6 |
| **Total rejected** | **61** |
| Collected | 30 |

## Licence or provenance (31)

| Candidate | Count | Reason |
|---|---:|---|
| anthropics/skills document skills: docx, pdf, pptx, xlsx | 4 | No root licence in that repository; per-skill licence status was conflicting across sources and copies found in this run (proprietary terms in one copy, Apache-2.0 claims elsewhere), so not verified to the required standard. |
| anthropics/skills doc-coauthoring | 1 | No per-skill licence file found. |
| sickn33/agentic-awesome-skills (collection) | 1 | Original writing under CC BY 4.0, which is outside the allowed licence list, and imported third-party skills keep their own terms. |
| lionelsimai/claude-skills-collection (collection) | 1 | Aggregated collection; per-skill provenance and licence not verified individually. |
| skymined/awesome-claude-codex-skills (directory) | 1 | Directory aggregating skills from many source repositories; its licence does not license the listed skills. |
| lichihho/awesome-claude-skills (list) | 1 | Awesome-list of links; not a skill source with a verified licence for the linked skills. |
| YangsonHung/awesome-agent-skills: shipvela-publish | 1 | Proprietary hosting service with plan limits, despite an MIT client. |
| khasky awesome-humanize-en (archived repository) | 1 | Carried a separate licence note that was not verified in this run. |
| suhanr/next-gen-claude-skills third-party bundled plugins | 20 | Redistributed from other authors under their own MIT/Apache-2.0 licences; excluded here to avoid duplicate collection and mixed provenance. Only the repository's original skills were collected. |

## Quality, scope, or portability (24)

| Candidate | Count | Reason |
|---|---:|---|
| mostafa-drz/claude-skills: weather, clean-copy, emotional-recap, shop-research, should-i-buy, creative-studio | 6 | Outside the four target categories, tied to personal data, a specific desktop/clipboard, or live shopping/browser accounts. |
| greedychipmunk/agent-skills: five elizaOS skills, five Godot skills, roblox-game-developer, blog-manager | 12 | Single-framework or game/content niches outside the four target categories. |
| gomining-ai/gomining-agent-skills: gomining-vip | 1 | Describes one proprietary product's loyalty program; not a general reusable skill. |
| victoralcazardev/skills: ask-seniors, seniors-council, ask-juniors, close-session, setup-skills | 5 | Depend on sibling scripts, local multi-model configuration, or session/git side effects; not portable as standalone reference skills. |

## Duplicate or near-duplicate (6)

| Candidate | Count | Reason |
|---|---:|---|
| khasky api-design | 1 | Duplicates collected api-design-engineer. |
| khasky bug-fix | 1 | Duplicates collected systematic-debugger. |
| khasky security-audit | 1 | Substantially overlaps collected hardening. |
| greedychipmunk mcp-builder / suhanr mcp-server-builder pair | 1 | Duplicate pair; deferred rather than collecting two versions of the same skill. |
| mostafa-drz skill-creator / suhanr skill-author pair | 1 | Duplicate pair outside the four target categories. |
| greedychipmunk github | 1 | Overlaps pull-request workflow skills already represented; too broad as a standalone entry. |

## Notes

- No GPL, proprietary, or unclear-licence skill was collected.
- Collected skills are adaptations, not verbatim copies, and each carries Source, Author, Licence, and Source URL in its header.
- Bundled scripts/references from source repositories were not copied; each collected SKILL.md points back to its source repository for those.


---

# Rejected candidates

Total rejected: 9 (licence: 3, quality/language: 4, duplicate: 2). Collected: 32.

## Licence (3)

- ComposioHQ/awesome-claude-skills - no root LICENSE file found via GitHub; per-skill terms vary, so the collection was not used as a source.
- anthropics/skills `doc-coauthoring` - no per-skill LICENSE.txt found, unlike the collected Anthropic skills, so it was excluded.
- doloopz94/doloopz-muse-skills - root licence is MIT but the repository bundles third-party material with mixed terms, so individual skills were not taken from it.

## Quality / language (4)

- glebis/claude-skills `nielsen-heuristics` - the SKILL.md is only a moved/redirect notice, not a usable skill.
- ShayanSpiel/Skills `02-content-writing-fa` - Persian-language skill; this reference is English only.
- ShayanSpiel/Skills `03-translation-fa` - Persian translation skill; this reference is English only.
- anthropics/skills `brand-guidelines` - Anthropic-specific brand identity, not a generic reusable design skill.

## Duplicate (2)

- alirezarezvani/claude-skills `seo-audit` - overlaps the collected ShayanSpiel `seo` skill; one canonical SEO skill kept.
- IbrahimSobh/AISkills `tweet-post` - narrower overlap with the collected `social-content` skill; one canonical social skill kept.


---

# Rejected Script Candidates

These are candidate utility ideas rejected at selection/design stage before
writing, counted by reason. No external repository was copied or audited for
this batch; the accepted set is entirely original (see
`ATTRIBUTION-scripts.md`), which is also why the licence row below records a
rejected *approach* rather than named third-party projects.

| Reason | Count | What was rejected |
|---|---:|---|
| Licence | 1 | Copying snippets from memory / unattributed sources whose MIT/Apache-2.0/BSD/CC0 status could not be verified from the source. Replaced by original implementations. |
| Safety | 6 | (1) file-upload / pastebin sender, (2) duplicate-file deleter, (3) old-file cleanup deleter, (4) in-place mass renamer, (5) environment-variable value dumper, (6) network/port scanner. Each would send data externally, delete files, expose secrets, or probe a network. Safer read-only/preview equivalents were kept where possible. |
| Quality | 3 | (1) scripts needing third-party packages for a trivial job, (2) one-liner wrappers duplicating a single shell command with no added value, (3) GUI-only helpers that cannot be verified headlessly. |
| Duplicate | 4 | Near-duplicates of accepted tools: a second word counter, a second checksum tool (MD5 variant), a second line counter, and a JSON validator overlapping the JSON pretty-printer. One canonical tool per job was kept. |
| **Total rejected** | **14** | |

Accepted: 25 scripts (24 Python, 1 Bash), all original, all MIT.


---

# Rejected Templates

Source: original
Author: ai-agents-complete-reference contributors
Licence: MIT

## Counts

- Collected candidates accepted: 0
- Collected candidates rejected: 0
- Reason: no third-party templates were collected for this set; all 30 templates are original, avoiding GPL, unclear-licence, and duplicate risks entirely.

## Deduplication Check

Checked against the 12 existing templates (skill, connector, agent-task, delivery-report, project-plan, decision-log, release-checklist, research-report, content-brief, comparison-table, risk-register, meeting). None of the 30 new templates duplicates those types.

## Licence Rule Applied

Collected templates would only be accepted under MIT, Apache-2.0, BSD, or CC0 with verification. GPL or unclear-licence material would be rejected and listed here with its source.
