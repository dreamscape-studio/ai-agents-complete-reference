#!/usr/bin/env python3
"""Print a meeting brief skeleton from title, attendees, and goal. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse
def main():
 p=argparse.ArgumentParser(description='Meeting brief skeleton');p.add_argument('title');p.add_argument('--attendees',default='');p.add_argument('--goal',default='');a=p.parse_args()
 print(f'# {a.title}\n\nAttendees: {a.attendees}\nGoal: {a.goal}\n\n## Decisions needed\n- \n\n## Sources\n- \n\n## Open questions\n- ')
if __name__=='__main__': main()
