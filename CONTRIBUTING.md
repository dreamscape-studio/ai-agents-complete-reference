# Contributing

Thanks for your interest. This is an unofficial community reference; contributions
are welcome under these rules. By taking part you agree to the
[Code of Conduct](CODE_OF_CONDUCT.md).

## Rules

1. **Original or permissively licensed only.** Your own explanations, examples,
   and templates — or collected material under a clear permissive licence
   (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, CC0, or CC-BY-4.0 with attribution) with source, author, and licence recorded in the
   file header and in [ATTRIBUTION.md](ATTRIBUTION.md). No internal code, no
   copied protected text, no unclear-licence content.
2. **No private data, ever.** No people's names or accounts, invite links,
   keys, or private project files.
3. **Honest limits.** Every capability is stated with its limits; no marketing
   claims and no numbers without a source and date.
4. **English only.** Clear headings and working internal links.
5. **Safe scripts.** Offline, read-only by default, standard library only
   (Python) or plain Bash, never requesting or printing secrets.
6. **Verify before submitting.** Actually try the example, skill, or script
   and state the result.

## Before you open a pull request

Run the repository check; it must pass:

```bash
python3 scripts/dev/verify_repo.py
```

It verifies internal links, English-only content, licence/attribution headers,
and that the counts in the README badges match the real files. CI runs the same
check on every push and pull request.

If you add or remove items, update the matching index
([skills/README.md](skills/README.md), [scripts/README.md](scripts/README.md),
[templates/README.md](templates/README.md), [bundles/README.md](bundles/README.md),
[agents/README.md](agents/README.md)), plus `catalog.json` and the site where counts change,
the README counts, and [CHANGELOG.md](CHANGELOG.md).

## Where to add

- Capability explanation: `docs/` or `docs/capabilities/`
- Workflow example: `docs/05-workflows.md` or `examples/`
- Ready-made skill: a new folder with a `SKILL.md` under `skills/<category>/`
- Script: `scripts/<category>/` with a header stating what it does
- Template: `templates/` or `templates/<category>/`
- Bundle: `bundles/<name>/` with `README.md` and `MANIFEST.md`
- Agent reference: `agents/<slug>/` following an existing agent's structure, with dated sources and NOT VERIFIED marks

## Reporting problems

Use the issue templates. For security problems see [SECURITY.md](SECURITY.md);
for where to ask what, see [SUPPORT.md](SUPPORT.md).

## Good first contributions

- A correction with a dated official source (pricing, limits, channels).
- A new personal agent reference following an existing agent's structure.
- A deeper worked example or failure mode for an existing skill.
- A site-interface translation in site/i18n.js (content stays English-only).

Run both gates before opening a pull request:

```bash
python3 scripts/dev/verify_repo.py
python3 tools/skill_quality.py
```

See [ROADMAP.md](ROADMAP.md) for direction and non-goals.
