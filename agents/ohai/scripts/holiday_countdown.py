#!/usr/bin/env python3
"""Countdown checklist before a family holiday.
Example: holiday_countdown.py --departure 2026-08-01 --today 2026-07-20
"""
import argparse
from datetime import date,timedelta
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--departure",required=True)
    p.add_argument("--today",default=None); a=p.parse_args()
    dep=date.fromisoformat(a.departure); today=date.fromisoformat(a.today) if a.today else date.today()
    steps=[(28,"Check passports, insurance, pet/plant cover"),(14,"Order currency, confirm bookings (human step)"),(7,"Packing list per person, laundry plan"),(2,"Pack, charge devices, home shutdown list"),(0,"Leave-by time, documents held by named adult")]
    print(f"{(dep-today).days} days to departure {dep}")
    for days_before,label in steps:
        when=dep-timedelta(days=days_before)
        print(f"{'DONE WINDOW' if when<today else 'by '+str(when)}: {label}")
if __name__=="__main__": main()
