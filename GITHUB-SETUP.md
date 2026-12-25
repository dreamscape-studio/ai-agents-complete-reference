# GitHub setup — Muse - Complete - Reference

Apply these settings when publishing. The repository is unofficial; keep that
word in the description and at the top of the README.

- Repository name: `muse-complete-reference`
- Display name: Muse - Complete - Reference
- Licence: MIT (Copyright (c) 2026 DreamScape) for original material;
  collected items keep their licences in ATTRIBUTION.md
- Description: The complete unofficial reference for Muse: 4181 skills, 1022 prompts, 1132 templates, 1002 safe scripts, 143 bundles, playbooks, troubleshooting, worksheets, message packs, checklists, glossaries, decision trees, rubrics, connector guides and workflows, with a searchable catalog.
- Topics: muse, ai-agent, agent-skills, skills, templates, scripts, prompts, playbooks, checklists, automation, productivity, ai-tools, reference, bundles, prompt-engineering, catalog
- Social preview image: upload `assets/social-preview.png` (1280x640)
  under Settings -> General -> Social preview.
- Banner: `assets/banner.svg` is linked at the top of the README.
- Release: tag `v5.0.0`, title `v5.0.0 — Muse - Complete - Reference`,
  notes from RELEASE-NOTES.md.
- GitHub Pages (catalog site): Settings -> Pages -> Build and deployment
  -> Source: Deploy from a branch -> Branch: main, folder: / (root).
  The searchable catalog then lives at https://<owner>.github.io/muse-complete-reference/site/
  and catalog.json at the site root. No build step is needed.
- Visibility: public. Issues: on. Discussions: optional. Wiki: off
  (docs live in the repo). Projects: off.
- About section: description + topics above; website empty or
  https://muse.ai, with unofficial clarity kept in the README.
- Before publishing: run `python3 scripts/dev/verify_repo.py` (must PASS),
  confirm no private data, and keep ATTRIBUTION.md in place.
