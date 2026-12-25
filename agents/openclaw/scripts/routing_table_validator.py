#!/usr/bin/env python3
"""Validate a model routing CSV.

Columns: task_class,privacy,primary,fallback. Flags missing fallbacks,
private tasks routed to a model you marked hosted with --hosted, and
duplicate task classes. Read-only.
"""
import argparse, csv, sys

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csvfile", help="routing table CSV")
    ap.add_argument("--hosted", action="append", default=[],
                    help="model name considered hosted (repeatable)")
    args = ap.parse_args()
    hosted = {h.lower() for h in args.hosted}
    problems = 0
    seen = set()
    with open(args.csvfile, newline="", encoding="utf-8") as f:
        for n, row in enumerate(csv.DictReader(f), 2):
            task = (row.get("task_class") or "").strip()
            if task.lower() in seen:
                print(f"line {n}: duplicate task_class {task!r}"); problems += 1
            seen.add(task.lower())
            if not (row.get("fallback") or "").strip():
                print(f"line {n}: {task} has no fallback"); problems += 1
            privacy = (row.get("privacy") or "").strip().lower()
            primary = (row.get("primary") or "").strip()
            if privacy == "private" and primary.lower() in hosted:
                print(f"line {n}: private task {task} routed to hosted model {primary}"); problems += 1
    print(f"{len(seen)} task class(es), {problems} problem(s).")
    return 0 if problems == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
