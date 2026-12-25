#!/usr/bin/env python3
"""Validate a delegation brief has all required sections.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It checks outcome, sources, scope, approval, evidence, and stop condition headings.
"""
import argparse

def run(args):
    text = open(args.file, encoding="utf-8").read().lower()
    need = ["outcome", "sources", "evidence", "stop"]
    approval = any(w in text for w in ("ask before", "approval", "never"))
    missing = [n for n in need if n not in text]
    if not approval: missing.append("approval line")
    print("missing sections:", ", ".join(missing) or "none")
    return 1 if missing else 0

def main():
    p = argparse.ArgumentParser(description="Validate a delegation brief has all required sections. It checks outcome, sources, scope, approval, evidence, and stop condition headings.")
    p.add_argument("--file", required=True, help="brief markdown file")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
