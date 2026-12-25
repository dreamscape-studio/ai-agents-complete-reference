#!/usr/bin/env python3
# email_batch_time_saved.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 email_batch_time_saved.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Time saved by batching email instead of checking constantly.

Usage: python3 email_batch_time_saved.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    now=a.checks_per_day*a.minutes_per_check; batched=a.batches_per_day*a.minutes_per_batch
    return f"current_minutes_per_day: {now:.0f}\nbatched_minutes_per_day: {batched:.0f}\nsaved_minutes_per_day: {now-batched:.0f}\nsaved_hours_per_week: {(now-batched)*5/60:.1f}"


def main():
    p = argparse.ArgumentParser(description='Time saved by batching email instead of checking constantly')
    p.add_argument("--checks-per-day", type=int, default=24, help='Current checks per day')
    p.add_argument("--minutes-per-check", type=float, default=4, help='Minutes lost per check incl refocus')
    p.add_argument("--batches-per-day", type=int, default=3, help='Planned batches')
    p.add_argument("--minutes-per-batch", type=float, default=15, help='Minutes per batch')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
