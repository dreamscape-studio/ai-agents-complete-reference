#!/usr/bin/env python3
"""Validate a message pack file: each message needs a heading and a gate where external."""
import argparse, re
EXTERNAL = ["send","book","buy","submit","invite","pay"]
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a = p.parse_args()
    text = open(a.file, encoding="utf-8").read()
    sections = re.split(r"^## ", text, flags=re.M)[1:]
    problems = 0
    for sec in sections:
        title = sec.splitlines()[0] if sec.splitlines() else "?"
        low = sec.lower()
        if any(k in low for k in EXTERNAL) and "ask me" not in low and "approval" not in low and "do not" not in low:
            print(f"NO GATE: {title}"); problems += 1
    print(f"{len(sections)} messages, {problems} missing an approval gate.")
if __name__ == "__main__":
    main()
