#!/usr/bin/env python3
"""Generate a meeting brief skeleton.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It attendees, purpose, decisions, actions, and questions sections.
"""
import argparse

def run(args):
    print(f"# Meeting brief: {args.title}")
    for section in ["Attendees", "Purpose", "Last decisions", "Open actions", "Questions"]:
        print(f"\n## {section}\n- ")
    return 0

def main():
    p = argparse.ArgumentParser(description="Generate a meeting brief skeleton. It attendees, purpose, decisions, actions, and questions sections.")
    p.add_argument("--title", required=True, help="meeting title")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
