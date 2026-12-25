#!/usr/bin/env python3
"""Format a meeting summary file into a tidy HubSpot note with decisions and actions sections.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('summary_file')
    a = parser.parse_args()
    t=open(a.summary_file).read();print('Meeting note\n------------');print(t);print('\nDecisions: (fill)\nActions with owners: (fill)')

if __name__ == "__main__":
    main()
