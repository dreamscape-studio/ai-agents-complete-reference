#!/usr/bin/env python3
# weekly_capacity_plan.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 weekly_capacity_plan.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Weekly capacity after meetings and admin.

Usage: python3 weekly_capacity_plan.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    free=a.work_hours-a.meeting_hours-a.admin_hours; deep=free*a.focus_percent/100
    return f"uncommitted_hours: {free:.1f}\ndeep_work_hours: {deep:.1f}\nshallow_hours: {free-deep:.1f}\nmeeting_share_percent: {a.meeting_hours/a.work_hours*100:.0f}"


def main():
    p = argparse.ArgumentParser(description='Weekly capacity after meetings and admin')
    p.add_argument("--work-hours", type=float, default=40, help='Work hours per week')
    p.add_argument("--meeting-hours", type=float, default=9, help='Meeting hours')
    p.add_argument("--admin-hours", type=float, default=4, help='Admin hours')
    p.add_argument("--focus-percent", type=float, default=70, help='Percent of remaining for deep work')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
