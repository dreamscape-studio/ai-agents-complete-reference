#!/usr/bin/env python3
"""Quiet Hours Checker — Fambot family-logistics utility.

Test whether a proposed notification time falls inside family quiet hours
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 quiet_hours_checker.py --help
"""
import argparse, datetime
def mins(s):
    t=datetime.datetime.strptime(s,"%H:%M"); return t.hour*60+t.minute
def main():
    p=argparse.ArgumentParser(description="Check whether a notification time falls inside quiet hours (may wrap midnight).")
    p.add_argument("--time",required=True,help="proposed time HH:MM")
    p.add_argument("--quiet-start",default="21:30"); p.add_argument("--quiet-end",default="07:00")
    a=p.parse_args(); t,s,e=mins(a.time),mins(a.quiet_start),mins(a.quiet_end)
    inside=(s<=t<e) if s<e else (t>=s or t<e)
    print(f"{a.time} is {'INSIDE' if inside else 'outside'} quiet hours {a.quiet_start}-{a.quiet_end}")
    if inside: print("suggestion: hold non-urgent digest items until quiet hours end; schedule-change urgency is a family decision")
if __name__=="__main__": main()
