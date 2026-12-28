# GitHub setup — AI Agents - Complete - Reference

Apply these settings when publishing. The repository is unofficial; keep that
word in the description and at the top of the README.

- Repository name: `ai-agents-complete-reference`
- Display name: AI Agents - Complete - Reference
- Licence: MIT (Copyright (c) 2026 DreamScape) for original material;
  collected items keep their licences in ATTRIBUTION.md
- Description (v17.0.0 prep numbers, NOT yet published; apply only when the
  v17.0.0 release is actually published at delivery, not for unreleased main): AI Agents - Complete -
  Reference: the complete unofficial reference for personal AI agents —
  Muse plus 43 agent references, 4216 skills, 1022 prompts, 1132
  templates, 1003 safe scripts, 143 bundles, playbooks, checklists,
  glossaries, decision trees, rubrics, connector guides and workflows,
  with a searchable catalog of 40,432 items. MIT.
- Topics: ai-agents, personal-agent, muse, ai-agent, agent-skills, skills, templates, scripts, prompts, playbooks, checklists, automation, productivity, ai-tools, reference, bundles, prompt-engineering, catalog
- Social preview image: upload `assets/social-preview.png` (1280x640)
  under Settings -> General -> Social preview.
- Banner: `assets/banner.svg` is linked at the top of the README.
- Release: latest published tag `v16.0.0`, title `v16.0.0 — 40 agents: Personal.ai,
  Open Interpreter, LM Studio added`, notes from RELEASE-NOTES.md. A pushed VERSION
  without its matching GitHub Release (marked Latest) is an incomplete
  release; `scripts/dev/verify_repo.py` gates on this.
- GitHub Pages (catalog site): Settings -> Pages -> Build and deployment
  -> Source: Deploy from a branch -> Branch: main, folder: / (root).
  The searchable catalog then lives at https://<owner>.github.io/ai-agents-complete-reference/site/
  and catalog.json at the site root. No build step is needed.
- Visibility: public. Issues: on. Discussions: optional. Wiki: off
  (docs live in the repo). Projects: off.
- About section: description + topics above; website https://dreamscape-studio.github.io/ai-agents-complete-reference/site/ (catalog), with unofficial clarity kept in the README.
- Before publishing: run `python3 scripts/dev/verify_repo.py` (must PASS),
  confirm no private data, and keep ATTRIBUTION.md in place.
