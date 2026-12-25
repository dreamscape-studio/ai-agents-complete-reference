#!/usr/bin/env python3
"""Early Dismissal Planner — Fambot family-logistics utility.

Compute leave-by time from dismissal time, travel minutes, and buffer
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 early_dismissal_planner.py --help
"""
import argparse, datetime
def main():
    p=argparse.ArgumentParser(description="Compute leave-by time for an early dismissal pickup.")
    p.add_argument("--dismissal",required=True,help="dismissal time HH:MM")
    p.add_argument("--travel-minutes",type=int,required=True)
    p.add_argument("--buffer-minutes",type=int,default=10)
    p.add_argument("--owner",default="assigned parent")
    a=p.parse_args()
    t=datetime.datetime.strptime(a.dismissal,"%H:%M")
    leave=t-datetime.timedelta(minutes=a.travel_minutes+a.buffer_minutes)
    print(f"dismissal: {a.dismissal}")
    print(f"travel: {a.travel_minutes} min, buffer: {a.buffer_minutes} min")
    print(f"{a.owner} should leave by {leave.strftime('%H:%M')}")
if __name__=="__main__": main()
