#!/usr/bin/env python3
"""Build a Friday client wrap skeleton from a Space updates text file.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('client');parser.add_argument('updates_file')
    a = parser.parse_args()
    print(f'Friday wrap: {a.client}');print(open(a.updates_file).read());print('Blockers: (fill)\nNext dated step: (fill)')

if __name__ == "__main__":
    main()
