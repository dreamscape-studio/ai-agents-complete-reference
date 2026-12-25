#!/usr/bin/env python3
"""Lint a Doti task brief for goal, constraints, approval gate, and report format."""
import argparse, sys
CHECKS = {
    "goal": ["goal", "outcome", "i need", "please"],
    "constraint": ["budget", "deadline", "under $", "by ", "must not", "do not"],
    "approval gate": ["ask me before", "approval", "do not send", "do not buy", "do not book", "do not submit"],
    "report format": ["report", "summarize", "summary", "table", "text me"],
}
def lint(text):
    low = text.lower()
    return {name: any(k in low for k in keys) for name, keys in CHECKS.items()}
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("brief", nargs="?", help="brief text; reads stdin if omitted")
    a = p.parse_args()
    text = a.brief if a.brief else sys.stdin.read()
    result = lint(text)
    for name, ok in result.items():
        print(f"{'OK  ' if ok else 'MISS'} {name}")
    if not all(result.values()):
        print("Add the missing parts before texting Doti; blanks become guesses.")
        return 1
    print("Brief carries goal, constraints, gate, and report format.")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
