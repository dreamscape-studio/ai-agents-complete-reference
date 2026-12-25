#!/usr/bin/env python3
"""Check a schedule CSV for overlapping jobs.

CSV columns: name,start,end with HH:MM times. Reports overlapping pairs so
jobs can be staggered. Read-only.
"""
import argparse, csv, sys

def minutes(text):
    h, m = text.strip().split(":")
    return int(h) * 60 + int(m)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csvfile", help="CSV with name,start,end columns (HH:MM)")
    args = ap.parse_args()
    jobs = []
    with open(args.csvfile, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            jobs.append((row["name"], minutes(row["start"]), minutes(row["end"])))
    problems = 0
    for i, (name_a, start_a, end_a) in enumerate(jobs):
        if end_a <= start_a:
            print(f"INVALID {name_a}: end is not after start"); problems += 1
        for name_b, start_b, end_b in jobs[i + 1:]:
            if start_a < end_b and start_b < end_a:
                print(f"OVERLAP {name_a} and {name_b}"); problems += 1
    print(f"{len(jobs)} jobs, {problems} problem(s).")
    return 0 if problems == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
