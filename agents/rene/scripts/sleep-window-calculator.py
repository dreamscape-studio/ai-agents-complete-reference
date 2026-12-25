#!/usr/bin/env python3
"""Compute a wind-down start from wake time and target sleep duration (general scheduling only).

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse
from datetime import datetime, timedelta
p=argparse.ArgumentParser(description="Wind-down start from wake time + target sleep hours")
p.add_argument("--wake",required=True,help="Wake time HH:MM")
p.add_argument("--sleep-hours",type=float,default=8.0)
p.add_argument("--wind-down-minutes",type=int,default=60)
a=p.parse_args()
wake=datetime.strptime(a.wake,"%H:%M")
bed=wake-timedelta(hours=a.sleep_hours)
print(f"Wake: {a.wake}")
print(f"In-bed target: {bed:%H:%M} (previous evening if before wake)")
print(f"Wind-down start: {bed-timedelta(minutes=a.wind_down_minutes):%H:%M}")
print("General scheduling information only; not medical advice.")
