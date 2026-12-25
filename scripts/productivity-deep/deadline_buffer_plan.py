#!/usr/bin/env python3
# deadline_buffer_plan.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 deadline_buffer_plan.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Start date offset with a safety buffer before a deadline.

Usage: python3 deadline_buffer_plan.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    planned=a.work_days*(1+a.buffer_percent/100)
    return f"planned_days_with_buffer: {planned:.1f}\nbuffer_days: {planned-a.work_days:.1f}\ntotal_focus_hours: {a.work_days*a.hours_per_day:.0f}\nstart_this_many_workdays_before_deadline: {planned:.0f}"


def main():
    p = argparse.ArgumentParser(description='Start date offset with a safety buffer before a deadline')
    p.add_argument("--work-days", type=float, default=10, help='Estimated work days')
    p.add_argument("--buffer-percent", type=float, default=25, help='Buffer percent')
    p.add_argument("--hours-per-day", type=float, default=5, help='Productive hours per day')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
