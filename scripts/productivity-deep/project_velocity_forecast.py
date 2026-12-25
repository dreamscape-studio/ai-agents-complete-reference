#!/usr/bin/env python3
# project_velocity_forecast.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 project_velocity_forecast.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Sprints to finish a backlog at current velocity.

Usage: python3 project_velocity_forecast.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    sprints=math.ceil(a.backlog_points/a.velocity)
    return f"sprints_needed: {sprints}\nweeks_needed: {sprints*a.sprint_weeks:.0f}\npoints_per_week: {a.velocity/a.sprint_weeks:.1f}"


def main():
    p = argparse.ArgumentParser(description='Sprints to finish a backlog at current velocity')
    p.add_argument("--backlog-points", type=float, default=340, help='Backlog story points')
    p.add_argument("--velocity", type=float, default=42, help='Points per sprint')
    p.add_argument("--sprint-weeks", type=float, default=2, help='Weeks per sprint')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
