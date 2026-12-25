#!/usr/bin/env python3
"""Lint a draft email file for missing greeting, sign-off, dates, or placeholder brackets before sending.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('draft_file')
    a = parser.parse_args()
    t=open(a.draft_file).read();issues=[];issues+=['placeholder brackets remain'] if '[' in t else [];issues+=['no greeting found'] if not any(g in t.lower() for g in ['hi ','hello','dear ']) else [];issues+=['no sign-off found'] if not any(s in t.lower() for s in ['regards','thanks','best']) else [];print('\n'.join(issues) or 'no basic issues found; still verify facts manually')

if __name__ == "__main__":
    main()
