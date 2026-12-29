# Genspark scripts

> Unofficial community reference, checked 2026-12-25. Original writing under the repository MIT licence. Scripts are safe, standard-library only, read-only unless stated, and take no network action.

Measured count: 20 scripts (index excluded). Each supports `--help`.

- [Call script check](call_script_check.py) — Check a call script for disclosure, limits and escalation.
- [Citation extract](citation_extract.py) — Extract URLs from Markdown deliverables, grouped by file.
- [Connector register check](connector_register_check.py) — Validate a connector register CSV for missing revocation paths.
- [Cost per deliverable](cost_per_deliverable.py) — Compute credits and money per accepted deliverable.
- [Credit budget](credit_budget.py) — Allocate a Genspark credit allowance across deliverable types with a reserve.
- [Credit burn rate](credit_burn_rate.py) — Forecast when a credit pool runs out from dated usage entries.
- [Deliverable manifest](deliverable_manifest.py) — List deliverable files with sizes and SHA-256 hashes for handover.
- [Doc word count](doc_word_count.py) — Word and reading-time counts for documents and dictation.
- [Drive export audit](drive_export_audit.py) — Audit an exported AI Drive folder by type, age and duplicates.
- [Duplicate heading finder](duplicate_heading_finder.py) — Find repeated headings across Markdown deliverables.
- [Export bundle inventory](export_bundle_inventory.py) — List a zip export's contents without extracting it.
- [Filename normalizer](filename_normalizer.py) — Propose clean filenames for deliverables (dry run, renames nothing).
- [Free quota planner](free_quota_planner.py) — Route recurring tasks between Free Quota-eligible modes and credit modes.
- [Markdown link check](markdown_link_check.py) — Check that relative Markdown links resolve to real files.
- [Meeting action extract](meeting_action_extract.py) — Extract action-item lines from meeting notes.
- [Prompt lint](prompt_lint.py) — Lint a Genspark prompt for placeholders, gates and source rules.
- [Sheet csv profile](sheet_csv_profile.py) — Profile a CSV export: rows, columns, blanks and duplicate keys.
- [Slide outline check](slide_outline_check.py) — Check a Markdown slide outline for overcrowded slides.
- [Source freshness](source_freshness.py) — Flag dated facts in Markdown older than a threshold.
- [Task brief validator](task_brief_validator.py) — Validate a JSON task brief before sending it to Super Agent.
