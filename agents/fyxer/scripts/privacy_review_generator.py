#!/usr/bin/env python3
"""Print a Fyxer privacy review checklist tailored by data sensitivity level.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--sensitivity',choices=['standard','regulated'],default='standard')
    a = parser.parse_args()
    items=['training opt-out recorded','Space membership minimal','Viewer access reviewed','notetaker consent agreed'];items+=['DPA and region contracted','HIPAA BAA if health data','SSO SCIM audit logs scoped'] if a.sensitivity=='regulated' else [];print('\n'.join('- [ ] '+i for i in items))

if __name__ == "__main__":
    main()
