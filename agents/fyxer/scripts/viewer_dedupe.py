#!/usr/bin/env python3
"""Deduplicate a Viewer email list file and report duplicates removed.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('list_file')
    a = parser.parse_args()
    lines=[l.strip().lower() for l in open(a.list_file) if l.strip()];uniq=sorted(set(lines));print('\n'.join(uniq));print(f'{len(lines)-len(uniq)} duplicates removed')

if __name__ == "__main__":
    main()
