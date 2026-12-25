#!/usr/bin/env python3
"""Theme Day Checklist — Fambot family-logistics utility.

Build an evening-before checklist from theme requirements you supply
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 theme_day_checklist.py --help
"""
import argparse
def main():
    p=argparse.ArgumentParser(description="Build an evening-before theme day checklist from supplied requirements.")
    p.add_argument("--child",required=True); p.add_argument("--theme",required=True)
    p.add_argument("--wear",action="append",default=[],help="required clothing item (repeatable)")
    p.add_argument("--bring",action="append",default=[],help="paired bring-item (repeatable)")
    p.add_argument("--not-allowed",action="append",default=[],help="prohibited item (repeatable)")
    a=p.parse_args()
    print(f"# Theme day checklist: {a.child} - {a.theme}")
    for item in a.wear: print(f"- [ ] Lay out: {item}")
    for item in a.bring: print(f"- [ ] Pack by the door: {item}")
    for item in a.not_allowed: print(f"- [ ] Confirm NOT packed or worn: {item}")
    print("- [ ] Outfit tried on or checked for fit")
    print("- [ ] School bag staged with the outfit")
    print("- [ ] Morning needs no shopping or decisions")
if __name__=="__main__": main()
