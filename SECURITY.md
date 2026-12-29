# Security Policy

## Scope

This repository contains documentation, skills, templates, and small offline
scripts. It has no server, no accounts, and collects no data. The main
security concerns are therefore:

- a script that behaves unsafely (sends data, deletes files, asks for secrets);
- content that leaks private information or credentials;
- a skill or template that instructs unsafe behaviour.

## Reporting

Please do not post secrets or private data in a public issue. If you find a
security problem:

1. Use GitHub Private Vulnerability Reporting for this repository
   (Security tab, "Report a vulnerability") describing the file and the
   risk, without including any secret values. If that is unavailable,
   use the correction issue template with the title prefixed
   "Security report:" and no secret values.
2. If the problem involves exposed credentials, say so in the title so it is
   handled first, and rotate the exposed credential on your side immediately.

## Script safety rules

Every script in `scripts/` must be offline, read-only by default, standard
library only (Python) or plain Bash, and must never request, print, or store
secrets. Contributions that break these rules are rejected; see
[CONTRIBUTING.md](CONTRIBUTING.md).
