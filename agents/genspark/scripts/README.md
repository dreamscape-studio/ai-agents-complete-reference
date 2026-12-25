# Genspark scripts

> Unofficial community reference, checked 2026-12-25. Original writing under the repository MIT licence. Scripts are safe, standard-library only, read-only unless stated, and take no network action.

Measured count: 20 scripts (index excluded). Each supports `--help`.

- [call_script_check.py](call_script_check.py) — Check a call script for disclosure, limits and escalation.
- [citation_extract.py](citation_extract.py) — Extract URLs from Markdown deliverables, grouped by file.
- [connector_register_check.py](connector_register_check.py) — Validate a connector register CSV for missing revocation paths.
- [cost_per_deliverable.py](cost_per_deliverable.py) — Compute credits and money per accepted deliverable.
- [credit_budget.py](credit_budget.py) — Allocate a Genspark credit allowance across deliverable types with a reserve.
- [credit_burn_rate.py](credit_burn_rate.py) — Forecast when a credit pool runs out from dated usage entries.
- [deliverable_manifest.py](deliverable_manifest.py) — List deliverable files with sizes and SHA-256 hashes for handover.
- [doc_word_count.py](doc_word_count.py) — Word and reading-time counts for documents and dictation.
- [drive_export_audit.py](drive_export_audit.py) — Audit an exported AI Drive folder by type, age and duplicates.
- [duplicate_heading_finder.py](duplicate_heading_finder.py) — Find repeated headings across Markdown deliverables.
- [export_bundle_inventory.py](export_bundle_inventory.py) — List a zip export's contents without extracting it.
- [filename_normalizer.py](filename_normalizer.py) — Propose clean filenames for deliverables (dry run, renames nothing).
- [free_quota_planner.py](free_quota_planner.py) — Route recurring tasks between Free Quota-eligible modes and credit modes.
- [markdown_link_check.py](markdown_link_check.py) — Check that relative Markdown links resolve to real files.
- [meeting_action_extract.py](meeting_action_extract.py) — Extract action-item lines from meeting notes.
- [prompt_lint.py](prompt_lint.py) — Lint a Genspark prompt for placeholders, gates and source rules.
- [sheet_csv_profile.py](sheet_csv_profile.py) — Profile a CSV export: rows, columns, blanks and duplicate keys.
- [slide_outline_check.py](slide_outline_check.py) — Check a Markdown slide outline for overcrowded slides.
- [source_freshness.py](source_freshness.py) — Flag dated facts in Markdown older than a threshold.
- [task_brief_validator.py](task_brief_validator.py) — Validate a JSON task brief before sending it to Super Agent.
