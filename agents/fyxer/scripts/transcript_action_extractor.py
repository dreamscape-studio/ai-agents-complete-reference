#!/usr/bin/env python3
"""Extract lines containing commitment verbs from a transcript text file.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('transcript_file')
    a = parser.parse_args()
    verbs=('will ','shall ','agree','promise','send ','deliver','by friday','by monday');hits=[l.strip() for l in open(a.transcript_file) if any(v in l.lower() for v in verbs)];print('\n'.join(hits) or 'no commitment lines found')

if __name__ == "__main__":
    main()
