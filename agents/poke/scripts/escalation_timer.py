#!/usr/bin/env python3
"""Minutes until an escalation deadline, with overdue flag."""
import argparse
from datetime import datetime

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--deadline", required=True, help="YYYY-MM-DD HH:MM")
    p.add_argument("--now", help="YYYY-MM-DD HH:MM (default: current local time)")
    a = p.parse_args()
    deadline = datetime.strptime(a.deadline, "%Y-%m-%d %H:%M")
    now = datetime.strptime(a.now, "%Y-%m-%d %H:%M") if a.now else datetime.now()
    minutes = int((deadline - now).total_seconds() // 60)
    print(f"{minutes} minutes" + (" (OVERDUE)" if minutes < 0 else ""))

if __name__ == "__main__": main()
