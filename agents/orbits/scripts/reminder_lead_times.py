#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Compute reminder times before an event."""
import argparse
from datetime import datetime,timedelta
def main():
    p=argparse.ArgumentParser(description="Reminder lead times before an event")
    p.add_argument("--event",default="2026-12-26 09:00")
    p.add_argument("--leads",default="1440,120,30",help="minutes before, comma separated")
    a=p.parse_args(); ev=datetime.strptime(a.event,"%Y-%m-%d %H:%M")
    for lead in a.leads.split(","):
        print(f"{lead} min before: {(ev-timedelta(minutes=int(lead))).strftime("%Y-%m-%d %H:%M")}")
if __name__=="__main__": main()
