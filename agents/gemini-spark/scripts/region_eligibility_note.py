#!/usr/bin/env python3
"""Print eligibility notes for a named country against the documented exclusion list. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse
EXCLUDED={'eea','european economic area','nigeria','switzerland','united kingdom','uk'}
def main():
 p=argparse.ArgumentParser(description='Documented exclusion check (help page, 2026-12-25)');p.add_argument('country');a=p.parse_args()
 print('EXCLUDED per help page' if a.country.lower() in EXCLUDED else 'Not in documented exclusion list; still verify plan, age 18+, personal account, History on')
if __name__=='__main__': main()
