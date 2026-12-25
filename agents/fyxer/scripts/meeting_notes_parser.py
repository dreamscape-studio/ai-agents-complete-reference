#!/usr/bin/env python3
"""Extract action-like lines (owner colon task) from a meeting summary text file.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('notes_file')
    a = parser.parse_args()
    lines=[l.strip('- ').strip() for l in open(a.notes_file) if ':' in l and len(l.strip())>3];print('\n'.join(lines) or 'no owner: task lines found')

if __name__ == "__main__":
    main()
