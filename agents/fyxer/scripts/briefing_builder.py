#!/usr/bin/env python3
"""Build a morning briefing skeleton from a follow-ups CSV and meetings text file.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('followups_csv');parser.add_argument('meetings_file')
    a = parser.parse_args()
    import csv;rows=list(csv.DictReader(open(a.followups_csv)));print('Top follow-ups:');[print(f"- {r.get('client')}: {r.get('task','')} (owner {r.get('owner')})") for r in rows[:5]];print('Meetings:');print(open(a.meetings_file).read())

if __name__ == "__main__":
    main()
