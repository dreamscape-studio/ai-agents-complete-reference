#!/usr/bin/env python3
# chore_rotation_schedule.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 chore_rotation_schedule.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Rotate chores among family members over weeks.

Usage: python3 chore_rotation_schedule.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    members=[m.strip() for m in a.members.split(",")]; chores=[c.strip() for c in a.chores.split(",")]
    lines=[]
    for week in range(a.weeks):
        pairs=[f"{members[i]}: {chores[(i+week)%len(chores)]}" for i in range(len(members))]
        lines.append(f"week {week+1}: " + "; ".join(pairs))
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(description='Rotate chores among family members over weeks')
    p.add_argument("--members", type=str, default='Alex,Sam,Jo', help='Member names comma list')
    p.add_argument("--chores", type=str, default='kitchen,bathroom,floors', help='Chores comma list')
    p.add_argument("--weeks", type=int, default=4, help='Weeks to plan')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
