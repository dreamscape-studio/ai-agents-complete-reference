#!/usr/bin/env python3
"""Inventory skills under a directory by reading SKILL.md front matter.

Reports name and description per skill and flags missing fields.
Reads files only; never executes skill code.
"""
import argparse, os, sys

def front_matter(path):
    fields = {}
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    if not lines or lines[0].strip() != "---":
        return fields
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", help="directory containing skill folders")
    args = ap.parse_args()
    problems = 0
    count = 0
    for dirpath, _dirs, filenames in os.walk(args.directory):
        if "SKILL.md" not in filenames:
            continue
        count += 1
        rel = os.path.relpath(os.path.join(dirpath, "SKILL.md"), args.directory)
        fields = front_matter(os.path.join(dirpath, "SKILL.md"))
        for required in ("name", "description"):
            if not fields.get(required):
                print(f"{rel}: missing {required}"); problems += 1
        print(f"{fields.get('name', '(unnamed)'):40s} {rel}")
    print(f"{count} skill(s), {problems} problem(s).")
    return 0 if problems == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
