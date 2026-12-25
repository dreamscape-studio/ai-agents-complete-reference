#!/usr/bin/env python3
"""Summarise a log file: level counts, date range, top error signatures.

Numbers and hex strings in messages are normalised so repeated errors group
together. Read-only; prints counts, not full log lines.
"""
import argparse, collections, re, sys

LEVEL = re.compile(r"\b(DEBUG|INFO|WARN|WARNING|ERROR|CRITICAL|FATAL)\b")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}")
NORMALISE = [(re.compile(r"0x[0-9a-fA-F]+"), "0xN"), (re.compile(r"\d+"), "N")]

def signature(line):
    text = DATE.sub("", line)
    for rx, repl in NORMALISE:
        text = rx.sub(repl, text)
    return " ".join(text.split())[:140]

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("logfile", help="log file to summarise")
    ap.add_argument("--top", type=int, default=10, help="error signatures to show (default 10)")
    args = ap.parse_args()
    levels = collections.Counter()
    errors = collections.Counter()
    first = last = None
    total = 0
    with open(args.logfile, encoding="utf-8", errors="replace") as f:
        for line in f:
            total += 1
            m = LEVEL.search(line)
            if m:
                levels[m.group(1)] += 1
                if m.group(1) in ("ERROR", "CRITICAL", "FATAL"):
                    errors[signature(line)] += 1
            d = DATE.search(line)
            if d:
                first = first or d.group(0)
                last = d.group(0)
    print(f"Lines: {total}")
    print(f"Span: {first or 'unknown'} to {last or 'unknown'}")
    for level, count in levels.most_common():
        print(f"{level}: {count}")
    if errors:
        print("Top error signatures:")
        for sig, count in errors.most_common(args.top):
            print(f"  {count:5d}  {sig}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
