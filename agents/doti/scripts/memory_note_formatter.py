#!/usr/bin/env python3
"""Format a memory-teaching text for Doti from preference, person, and forget fields."""
import argparse
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--remember", action="append", default=[], help="repeatable")
    p.add_argument("--forget", action="append", default=[], help="repeatable")
    p.add_argument("--confirm-topic", help="ask Doti to list what it stores about this")
    a = p.parse_args()
    lines = [f"Remember: {r}" for r in a.remember] + [f"Forget: {f}" for f in a.forget]
    if a.confirm_topic:
        lines.append(f"Confirm what you now have stored about {a.confirm_topic}, as a short list.")
    print("\n".join(lines) or "Nothing to format; pass --remember or --forget.")
if __name__ == "__main__":
    main()
